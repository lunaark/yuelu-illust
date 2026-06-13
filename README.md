# 月鹿配图 · yuelu-illust

> 把中文文章里的判断、流程、状态和隐喻，变成一张张亮米白、3D 黏土、有月鹿在里面认真干活的正文配图。
>
> 16:9 横版 | 月鹿 IP | 3D 亮米白 | 少量红橙蓝中文批注 | Codex / Claude Code Skill

---

## 这是什么

`yuelu-illust` 是一个配图 Skill，用来指导 AI 为中文文章、公众号长文、博客、方法论内容生成正文配图。

它不是通用插画 prompt，也不是 PPT 信息图模板。核心目标是：先理解文章里的认知锚点，再把其中一个判断、流程、结构、状态或隐喻，变成一张有记忆点的 16:9 解释图。

默认视觉 IP 是「月鹿」：奶白色小鹿、橙色月牙角、黑点眼、橙雀斑、苔绿斜挎包，3D 黏土 / Pixar 质感。月鹿必须参与画面的核心动作，正在认真做一件有点荒诞但成立的事，不是站在旁边的装饰。

**灵魂判据：如果去掉月鹿，图的核心隐喻还能完全成立，说明月鹿太装饰了——必须重写。**

> 致谢 / 灵感来源：本 skill 的「先找认知锚点 → 隐喻三步 → IP 承担核心动作 → 信息密度靠一个物件藏流程」这套方法论，借鉴自 [helloianneo/ian-xiaohei-illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations)（小黑怪诞正文配图）。本项目把画风从手绘黑线稿换成了月鹿 3D，并增加了三档生图自适应。

## 核心特点

- **隐喻三步**：抽象概念 → 物理动作 → 让月鹿承担动作。
- **信息密度靠「一个物件藏流程」**：流程/分流/闭环用「一台机器、一个分拣台、一条传送带」表达，而不是几个物件用箭头连。
- **三档生图自适应**：
  - **A 档**：Codex 内置 `image_gen`（官方 GPT-Image-2，中文最稳，首选）
  - **B 档**：非 Codex（如 Claude Code）走 `scripts/gen_illust.py` 调 API（支持图生图锁角色）
  - **C 档**：无生图通道时，只输出排好的提示词，让你去任意生图工具自己生成
- **中文校字关**：GPT-Image-2 中文偶发错字，生成后逐字校对、局部修。

## 安装

```bash
git clone https://github.com/lunaark/yuelu-illust.git
```

- **Codex**：把 `yuelu-illust/` 复制到 `${CODEX_HOME:-$HOME/.codex}/skills/`
- **Claude Code**：软链或复制到 `~/.claude/skills/`，并把 `config.env.example` 复制为 `config.env` 填入你的生图 API key。

## 怎么用

```text
Use $yuelu-illust 为这篇中文文章设计并生成几张月鹿 3D 正文配图。
```

先出 shot list（每张：放哪段后、主题、核心意思、结构类型、月鹿动作、中文标注），确认后单张生成。

## 目录结构

```text
yuelu-illust/
├── SKILL.md                      工作流主控（三档自适应）
├── references/
│   ├── composition-patterns.md   结构类型 + 隐喻三步 + 信息密度规则（大脑）
│   ├── yuelu-ip.md               月鹿母设 + 动作池
│   ├── style-dna-3d.md           3D 亮米白画风
│   ├── prompt-template.md        生图提示词模板（含 C 档降级）
│   └── qa-checklist.md           质控 + 中文校字关
├── scripts/gen_illust.py         B 档 API 生图（model 锁 gpt-image-2）
├── config.env.example            B 档配置模板（复制为 config.env 填 key）
└── agents/openai.yaml            Codex 识别
```

## 注意

- 图片里的中文越短越稳。每张图只讲一个核心结构。
- B 档生图 **模型必须用 `gpt-image-2`**，换豆包等其他模型中文会大量出错。
- AI 生图可能错字 / 风格漂移 / 多余标题，生成后需检查（见 qa-checklist）。
- `config.env`（含真实 key）已被 `.gitignore` 排除，不要提交。

## License

MIT
