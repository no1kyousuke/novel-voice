# Novel Voice · 小说改稿

一个面向中文小说作者的 Codex Skill。用自己的样稿校准叙述口吻，续写时接住上一幕，改稿时保留人物关系、线索顺序和指定台词。

## 看一个例子

父亲一直反对女儿离家。她临走前，父亲替她称了行李，限重二十公斤，实重十九点四公斤。

**女儿当场讲述**

> 爸把箱子从秤上搬下来。“十九公斤四百克。还能装六百克。”他头一回肯跟我商量带什么走。

**多年后回忆**

> 我爸那阵子天天劝我别去。劝到最后一天，他已经替我算好了，箱子里还能塞六百克。

同一件事，换一个讲述时间，女儿能说出口的话也会变。[更多改稿示例](references/scenes.md)

## 安装

下载 [ZIP 压缩包](https://github.com/no1kyousuke/novel-voice/archive/refs/heads/main.zip)，解压后将含有 `SKILL.md` 的文件夹改名为 `novel-voice`，放入 Codex 的个人技能目录 `$CODEX_HOME/skills/`。使用默认配置时，目录为 `~/.codex/skills/`。

也可以在个人技能目录里运行下面的命令。

```sh
git clone https://github.com/no1kyousuke/novel-voice.git
```

确认目录结构为 `skills/novel-voice/SKILL.md`。打开 Codex 新会话，输入 `$novel-voice` 调用。若列表尚未刷新，重启 Codex。

## 使用

把原文或章节文件和请求一起交给 Codex。以下提示词可以直接复制。

**按样稿续写**

> $novel-voice 第一章是我的样稿。接着第二章结尾的敲门声往下写 1500 字，用第一人称。门外的人知道真相，叙述者还不知道。

**局部改稿**

> $novel-voice 只改第 3 到第 6 段，让兄妹俩在争论时说话各有特点。保留“我没拿。”这句台词，其他段落逐字保留。

**根据检测报告复核**

> $novel-voice 对照我提供的朱雀报告和原稿，找出被标注的句子。先说明哪些地方重复解释了人物动机，再给我一版轻改稿。

检测反馈需要由作者提供。技能会按原文定位标注，实际检测结果以对应版本的复测为准。

## 本地校对

附带的 Python 脚本可独立运行，仅读取本地 UTF-8 文本，使用 Python 3 标准库。在仓库根目录运行，文件名替换成自己的稿件路径。

```sh
python -X utf8 scripts/check_chapter.py "原稿.txt"
python -X utf8 scripts/check_chapter.py "原稿.txt" --revision "修订稿.txt" --keep "我没拿。" --keep "旧车票"
```

第一条列出重复行首和整句所在的行号。第二条还会核对指定文字的出现次数及相对顺序。退出码 `0` 表示检查完成，`1` 表示指定文字需要复核，`2` 表示参数或文件有误。重复项只供编辑参考，脚本不计算 AI 概率。

## 许可

[MIT License](LICENSE)
