# writing-workflow

[English](README.md) | 中文

一个给 [Claude Code](https://docs.claude.com/en/docs/claude-code) 用的写作 skill，用于论文、报告和申请文书。

它要解决两个问题：

1. **文字质量。** 让 AI 写出的东西少一点"机器味"：不空泛、不重复、术语前后一致、数字有出处。
2. **判断归属。** 文章里的结论和主张必须是作者自己的。作者要为文章负责，所以 AI 只做读数、列候选解释、提问和审稿，不替作者下结论。

## 什么时候生效

只在你输入 `/writing-workflow` 时生效。skill 设置了 `disable-model-invocation: true`，Claude 不会自己启用它，也不会把这些规则套到你没有调用它的写作任务上。调用之后，规则在这次写作任务里一直有效，直到你说停。

## 工作流程

**第一步：先要两样东西。** 动笔之前，Claude 会向你要：

- **术语库**：这篇文章的术语表；
- **参考文章**：用来校准文风的范文，并问清楚它是参考结构、表达还是内容。

Claude 不会自己去找或者编一个术语库，因为它编出来的术语不是你选的。你还没有术语库的话，它可以根据你的材料起草一份，由你修改确认。

**第二步：动笔前的准备。**

- **大纲**：每节一句话，写明这一节要立住什么。
- **风格笔记**：把参考文章通读一遍，记下作者怎么下判断、怎么用限定词、怎么在一句话里同时写前提和例外。笔记交给你过目修改。参考文章只用来校准表达，不搬它的内容、观点和口头禅。
- **数字台账**：关键数字连同定义和来源文件登记在一张表里。正文里的数字只从台账取，因为旧笔记和旧对话里可能留着后来改过的数值。

**第三步：逐节写。** 正文一节一节写，每节写完停下来等你审。一次写完的全文深浅一样，难写的部分反而写浅了；前面一节的错误也会被后面接着用。摘要、邮件、一页纸的陈述这类短文可以一次写完。

写的时候：

- 适合学术论证的长句可以保留；一句话里有两个独立判断时再拆开；
- 少用排比；
- 同一个意思不换个说法再说一遍；
- 同一个概念全文只用术语库里那一个词。

每节写完后用脚本对照术语库检查禁用的同义词（见下文）。

## 谁写什么

下面这些部分由你自己写，Claude 不起草：

- 结论；
- 讨论；
- 摘要里的结论句；
- 引言里的贡献陈述。

在这些部分，Claude 负责列出结论需要回应的结果、提问、像审稿人那样指出超出证据的说法和漏掉的局限，并在你写完后润色语言。凡是改变了主张强弱的修改都会单独标出来。

在其他章节，这条线同样适用。Claude 不替你说某张图或某组数据"说明了"或"证明了"什么，而是分三层：

| 层级 | 例子 | 谁来做 |
|---|---|---|
| 读数 | recall 从 .30 升到 .82 | Claude，对照数据核实 |
| 解释 | 为什么升，什么机制 | Claude 列出候选解释和各自的正反证据，标明是候选；由你挑 |
| 主张 | 这证明了什么，能推广到哪里 | 你 |

Claude 会先问你怎么读，再说它的看法，以免它的读法先入为主。

## 图

- **激励图、流程图**：做成可编辑的矢量图，方便你调整和最后拍板。目前用 PowerPoint 原生形状和文本框画（不贴图片），再导出 PDF 给 LaTeX 用。
- **证据类图片**（结果图、截图、照片）：不用图像生成模型做，也不手画或改动任何数据点。结果图只能由绘图脚本在真实数据上生成，脚本和数据路径跟图一起保存；截图和照片只用你上传的原件，不做修改。

## 规则冲突怎么办

其他 skill（比如会起草结论、会生成示意图的那些）、CLAUDE.md、记忆或对话里的指令，可能和这里的规则相反。遇到这种情况，Claude 不自己决定听哪边，而是停在这一点上，说清楚哪两条规则冲突、各自要它怎么做，由你决定；不受冲突影响的部分照常推进。你的决定只在这次写作任务里有效。

## 安装

把 `skills/writing-workflow` 文件夹复制到 Claude Code 的 skill 目录：

- 对所有项目生效：`~/.claude/skills/writing-workflow/`
- 只对某个项目生效：`<项目>/.claude/skills/writing-workflow/`

```bash
git clone https://github.com/LhyJason/writing-workflow-skill.git
cp -r writing-workflow-skill/skills/writing-workflow ~/.claude/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/LhyJason/writing-workflow-skill.git
Copy-Item -Recurse writing-workflow-skill\skills\writing-workflow "$HOME\.claude\skills\"
```

装好后在 Claude Code 里输入 `/writing-workflow` 即可调用。

## 文件

```
skills/writing-workflow/
├── SKILL.md                 # 工作流规则（Claude 读的就是这个）
├── assets/
│   ├── glossary.md          # 术语库模板
│   ├── numbers-ledger.md    # 数字台账模板
│   └── style-notes.md       # 风格笔记模板
└── scripts/
    └── check_terms.py       # 检查草稿里的禁用同义词
```

`SKILL.md` 和模板用英文写，Claude 照样可以用中文和你交流、用中文写作。

### check_terms.py

读取术语库表格里的 `Term` 和 `Banned synonyms` 两列（表头也可以写成"术语""禁用…"），在草稿里找出禁用的同义词，并给出文件和行号。多个同义词用 `;` 分隔；空格可以匹配连字符和多个空格，大小写不敏感，中文术语同样可以匹配。只依赖 Python 标准库。

```bash
python skills/writing-workflow/scripts/check_terms.py glossary.md draft.md [more drafts...]
```

```
draft.md:1: "call market" -> use "continuous double auction"
draft.md:1: "batch-auction" -> use "continuous double auction"

2 banned synonym(s) found.
```

退出码：0 表示没找到，1 表示找到了禁用词，2 表示用法或术语库有误。

## License

[MIT](LICENSE)
