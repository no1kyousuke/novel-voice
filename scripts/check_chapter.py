"""本地核对中文小说的重复表达和指定原句，行号从 1 开始。"""

import argparse
import re
from collections import defaultdict
from pathlib import Path


def read_chapter(path):
    text = path.read_text(encoding="utf-8-sig")
    if not text.strip():
        raise ValueError(f"{path.name} 没有可读正文")
    return text


def repeated_phrases(text):
    openings = defaultdict(list)
    sentences = defaultdict(list)
    for number, line in enumerate(text.splitlines(), start=1):
        body = line.strip().lstrip('“「『‘"').strip()
        if not body or re.match(r"^(?:#|第\S{1,10}[章节回卷])", body):
            continue
        if len(body) >= 5:
            openings[body[:5]].append(number)
        for part in re.split(r"[。！？!?…]+", body):
            part = part.strip(' \t“”「」『』‘’"')
            if len(part) >= 8:
                sentences[part].append(number)
    for label, groups, minimum in (("行首", openings, 3), ("整句", sentences, 2)):
        matches = [(phrase, lines) for phrase, lines in groups.items() if len(lines) >= minimum]
        matches.sort(key=lambda pair: -len(pair[1]))
        for phrase, lines in matches[:10]:
            preview = phrase if len(phrase) <= 28 else phrase[:28] + "…"
            locations = "、".join(map(str, lines[:12]))
            print(f"{label}「{preview}」共 {len(lines)} 次，行号 {locations}")


def anchor_order(text, phrases):
    events = []
    for phrase in phrases:
        for match in re.finditer(re.escape(phrase), text):
            events.append((match.start(), phrase))
    return [phrase for _, phrase in sorted(events)]


def check_anchors(original, edited, phrases):
    valid = True
    for phrase in phrases:
        before = original.count(phrase)
        after = edited.count(phrase)
        if before == 0:
            print(f"原稿缺少指定文字「{phrase}」")
            valid = False
        elif before != after:
            print(f"「{phrase}」出现次数从 {before} 变为 {after}")
            valid = False
    if valid and anchor_order(original, phrases) != anchor_order(edited, phrases):
        print("指定文字的出现顺序发生变化")
        valid = False
    if valid:
        print(f"已核对 {len(phrases)} 项指定文字，次数和顺序一致")
    return valid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path, help="UTF-8 原稿")
    parser.add_argument("--revision", type=Path, help="UTF-8 修订稿")
    parser.add_argument("--keep", action="append", default=[], help="原样保留的文字，可多次指定")
    args = parser.parse_args()
    if args.keep and not args.revision:
        parser.error("核对指定文字需要 --revision")
    if any(not phrase.strip() for phrase in args.keep):
        parser.error("指定文字不能为空")
    try:
        original = read_chapter(args.original)
        edited = read_chapter(args.revision) if args.revision else None
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    for label, text in (("原稿", original), ("修订稿", edited)):
        if text is not None:
            print(f"{label}共 {len(text.splitlines())} 行，重复项仅供编辑复核")
            repeated_phrases(text)
    if args.keep and not check_anchors(original, edited, list(dict.fromkeys(args.keep))):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
