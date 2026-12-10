# writing-workflow

[English](README.md) | 中文

一个给 AI 编程助手用的写作 skill，用于论文、报告和申请文书。它采用 [Agent Skills](https://agentskills.io) 格式（一个含 `SKILL.md` 的文件夹），同一个文件夹可以在 **Claude Code**、**OpenAI Codex** 和 **Google Antigravity** 里使用。

它要解决两个问题：

1. **文字质量。** 让 AI 写出的东西少一点"机器味"：不空泛、不重复、术语前后一致、数字有出处。
2. **判断归属。** 文章里的结论和主张必须是作者自己的。作者要为文章负责，所以 AI 只做读数、列候选解释、提问和审稿，不替作者下结论。

## 什么时候生效

只在你明确调用时生效：

| 工具 | 调用方式 |
|---|---|
| Claude Code | `/writing-workflow` |
| OpenAI Codex（CLI / IDE） | `$writing-workflow`，或在 `/skills` 里选 |
| Google Antigravity | `/writing-workflow`，或在对话里点名要用 writing-workflow skill |

AI 不应该自己启用它，也不应该把这些规则套到你没有调用它的写作任务上。不同工具对这一点的保证程度不一样：

- **Claude Code**：有强制保证。`SKILL.md` 里的 `disable-model-invocation: true` 让模型不能自己加载这个 skill。
- **Codex**：有强制保证。`agents/openai.yaml` 设置了 `allow_implicit_invocation: false`，`$writing-workflow` 仍然可以用。
- **Antigravity**：没有强制保证。Antigravity 没有这类开关，只能在 skill 的描述里写明"只在用户点名时使用"。遇到看起来像写作的任务，AI 仍有可能自己用上它。

调用之后，规则在这次写作任务里一直有效，直到你说停。

## 工作流程

**第一步：先要两样东西。** 动笔之前，AI 会向你要：

- **术语库**：这篇文章的术语表；
- **参考文章**：用来校准文风的范文，并问清楚它是参考结构、表达还是内容；
- 如果文章有图，还会问有没有自己的**图表样式**（颜色、字体、尺寸）；没有的话，之后由 AI 从自带的配色里推荐一套。

AI 不会自己去找或者编一个术语库，因为它编出来的术语不是你选的。你还没有术语库的话，它可以根据你的材料起草一份，由你修改确认。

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

下面这些部分由你自己写，AI 不起草：

- 结论；
- 讨论；
- 摘要里的结论句；
- 引言里的贡献陈述。

在这些部分，AI 负责列出结论需要回应的结果、提问、像审稿人那样指出超出证据的说法和漏掉的局限，并在你写完后润色语言。凡是改变了主张强弱的修改都会单独标出来。

在其他章节，这条线同样适用。AI 不替你说某张图或某组数据"说明了"或"证明了"什么，而是分三层：

| 层级 | 例子 | 谁来做 |
|---|---|---|
| 读数 | recall 从 .30 升到 .82 | AI，对照数据核实 |
| 解释 | 为什么升，什么机制 | AI 列出候选解释和各自的正反证据，标明是候选；由你挑 |
| 主张 | 这证明了什么，能推广到哪里 | 你 |

AI 会先问你怎么读，再说它的看法，以免它的读法先入为主。

## 图

- **激励图、流程图**：做成可编辑的矢量图，方便你调整和最后拍板。目前用 PowerPoint 原生形状和文本框画（不贴图片），再导出 PDF 给 LaTeX 用。
- **证据类图片**（结果图、截图、照片）：不用图像生成模型做，也不手画或改动任何数据点。结果图只能由绘图脚本在真实数据上生成，脚本和数据路径跟图一起保存；截图和照片只用你上传的原件，不做修改。
- **配色**：所有颜色都从项目的图表样式文件里取；同一个概念在所有图里用同一个颜色，结果图和 PPT 示意图都一样。skill 自带三套配色，取自已发表论文的图，并核对过白底上的对比度和色盲模拟下的区分度。AI 会先看文章需要哪些图（有几组、组之间有没有顺序、以填充为主还是以线为主），推荐其中一套，由你决定；一篇文章只用一套。你也可以用自己的颜色。

  | 配色 | 适合 | 分类颜色 |
  |---|---|---|
  | A 粉蓝（默认） | 不超过 4 组；柱状图、小提琴图和折线图混用 | 填充 `#8AB2D1` `#EBB3CF` `#F3E19C` `#A9D9BB`，线和点 `#337BAC` `#DF81A5` `#F09B00` `#005F73`，灰 `#D5D1D1` / `#808080` |
  | B NPG | 5 组；每组一个颜色，填充和画线都能用 | `#E64B35` `#4DBBD5` `#3C5488` `#F39B7F` `#8491B4`，灰 `#808080` |
  | C 高对比（青、橙、红） | 两三条互相交叠的线；有顺序的系列 | `#016171` `#F09B00` `#AE2012`；有序 `#005F73` → `#9C2327`（6 级） |

  三套共用同样的强调色（`#E9687A` 配灰）、顺序色（`#D5E8F1` → `#337BAC`）、发散色（`#5293C9` → 白 → `#DF81A5`）和示意图用色（`#FDF5F1` `#BBD1E7` `#6D8BC3` `#E9B6BE` `#F3E19C`）。`assets/figure-style.mplstyle` 把字体、尺寸和所选配色的线条颜色应用到 matplotlib。

## 规则冲突怎么办

其他 skill（比如会起草结论、会生成示意图的那些）、项目说明文件（CLAUDE.md、AGENTS.md、GEMINI.md 等）、记忆或对话里的指令，可能和这里的规则相反。遇到这种情况，AI 不自己决定听哪边，而是停在这一点上，说清楚哪两条规则冲突、各自要它怎么做，由你决定；不受冲突影响的部分照常推进。你的决定只在这次写作任务里有效。

## 安装

把 `skills/writing-workflow` 文件夹复制到所用工具的 skill 目录。文件夹名必须保持 `writing-workflow`。

| 工具 | 对所有项目生效 | 只对某个项目生效 |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `<项目>/.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `<仓库>/.agents/skills/` |
| Google Antigravity | `~/.gemini/config/skills/`（旧版本：`~/.gemini/antigravity/skills/`） | `<工作区>/.agents/skills/` |

Codex 和 Antigravity 都会读 `<项目>/.agents/skills/`，所以在项目里放一份就能两边共用。

macOS / Linux：

```bash
git clone https://github.com/LhyJason/writing-workflow-skill.git
cp -r writing-workflow-skill/skills/writing-workflow ~/.claude/skills/          # Claude Code
cp -r writing-workflow-skill/skills/writing-workflow ~/.agents/skills/          # Codex
cp -r writing-workflow-skill/skills/writing-workflow ~/.gemini/config/skills/   # Antigravity
```

Windows PowerShell：

```powershell
git clone https://github.com/LhyJason/writing-workflow-skill.git
foreach ($d in "$HOME\.claude\skills", "$HOME\.agents\skills", "$HOME\.gemini\config\skills") {
  New-Item -ItemType Directory -Force $d | Out-Null
  Copy-Item -Recurse -Force writing-workflow-skill\skills\writing-workflow $d
}
```

只保留你用到的工具那几行即可。装好后重启工具或新开一个对话。在 Antigravity 里，助手面板的 Customizations 菜单会列出它找到的 skill；如果没有 `writing-workflow`，试试上面的旧版全局路径。这几个工具的 skill 目录会随版本变化，装不上时请以各自的官方文档为准：[Claude Code](https://docs.claude.com/en/docs/claude-code/skills)、[Codex](https://developers.openai.com/codex/skills)、[Antigravity](https://antigravity.google/docs/skills)。

## 文件

```
skills/writing-workflow/
├── SKILL.md                 # 工作流规则（AI 读的就是这个）
├── agents/
│   └── openai.yaml          # 仅 Codex 使用：禁止自动调用
├── assets/
│   ├── figure-style.md      # 图表样式：三套配色、规则、尺寸
│   ├── figure-style.mplstyle # matplotlib 样式：字体、尺寸、各配色的颜色循环
│   ├── glossary.md          # 术语库模板
│   ├── numbers-ledger.md    # 数字台账模板
│   └── style-notes.md       # 风格笔记模板
└── scripts/
    └── check_terms.py       # 检查草稿里的禁用同义词
```

`SKILL.md` 和模板用英文写，AI 照样可以用中文和你交流、用中文写作。

### check_terms.py

读取术语库表格里的 `Term` 和 `Banned synonyms` 两列（表头也可以写成"术语""禁用…"），在草稿里找出禁用的同义词，并给出文件和行号。多个同义词用 `;` 分隔；空格可以匹配连字符和多个空格，大小写不敏感，中文术语同样可以匹配。需要 Python 3，只依赖标准库。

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
