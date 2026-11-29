# Personal-Agent-Skills

个人 Agent 技能合集。每个技能遵循开放 Agent Skills 标准（`SKILL.md` + `scripts/` + `references/`），同一份目录可直接用于 Codex、WorkBuddy、Claude Code、Cursor、Gemini CLI 等 30+ 宿主。

## 技能索引

| 技能 | 用途 | 触发方式 |
|---|---|---|
| [exam-score-analysis](./exam-score-analysis/) | 中学考试成绩分析：联考/单校判定、班级与年级均分、排名对比、模拟上线、学生分层与短板诊断，产出 Excel 工作簿与教师会 PPT，并做单元格级核对 | `$exam-score-analysis` / 直接说"做个成绩分析" |

## 安装

每个技能是一个独立顶层目录，装到宿主扫描路径即可。以 `exam-score-analysis` 为例：

```bash
git clone --depth 1 https://github.com/DaDel7924/Personal-Agent-Skills.git /tmp/pas
cp -R /tmp/pas/exam-score-analysis ~/.agents/skills/
python3 -m pip install -r ~/.agents/skills/exam-score-analysis/requirements.txt
python3 ~/.agents/skills/exam-score-analysis/scripts/selftest.py
```

各宿主的技能目录：

| 宿主 | 用户级目录 | 调用 |
|---|---|---|
| Codex CLI / IDE | `~/.agents/skills/` | `$技能名` 或 `/skills` |
| WorkBuddy | `~/.workbuddy/skills/` | 描述匹配自动触发 |
| Claude Code | `~/.claude/skills/` | `/技能名` |
| Cursor / Gemini CLI / OpenCode | `~/.agents/skills/` | `@` 或描述匹配 |

一份真身 + 软链，可让多个宿主共用同一份：

```bash
ln -sfn ~/.agents/skills/exam-score-analysis ~/.workbuddy/skills/exam-score-analysis
```

## 仓库约定

- **一个技能一个顶层目录**，目录名与 `SKILL.md` 的 `name` 字段一致
- 每个技能自带 `README.md`（安装与跨宿主说明）、`requirements.txt`、`scripts/selftest.py`（装完先跑）
- 技能内不包含任何真实学生数据、学校名称或可识别信息；示例一律用虚构校名
- 许可证按技能粒度声明，见各技能目录内的 `LICENSE`

## 目录结构示例

```
Personal-Agent-Skills/
└── exam-score-analysis/
    ├── SKILL.md              # 主文件：触发描述 + 执行流程
    ├── README.md             # 安装、跨宿主、依赖
    ├── LICENSE               # MIT
    ├── requirements.txt
    ├── agents/openai.yaml    # 仅 Codex/ChatGPT 读取
    ├── references/           # 按需加载的参考文档
    └── scripts/              # 可执行脚本 + 自检
```

---

## Antigravity 插件模式（跨设备复用）

本仓库同时兼容 **Google Antigravity 插件格式**（根目录包含 `plugin.json`、`rules/AGENTS.md` 与 `skills/`），可在新电脑上一次性安装全部规则与技能：

- **全局规则 (`rules/AGENTS.md`)**：所有对话回复、工具调用摘要与交互提示一律使用中文。
- **内置技能 (`skills/`)**：
  - `exam-score-analysis`（同步自根目录 `exam-score-analysis/`）
  - `grill-me` / `grilling`（来自 `mattpocock/skills` 的多轮设计树深度访谈技能）

### 在新电脑上安装为 Antigravity 插件

#### 方式一：使用 Antigravity CLI（已安装 `agy` 时）

```bash
agy plugin install https://github.com/DaDel7924/Personal-Agent-Skills
```

#### 方式二：无需 `git` / `agy`（macOS / Linux 通用）

```bash
mkdir -p ~/.gemini/config/plugins/personal-agent-skills && \
curl -fsSL https://github.com/DaDel7924/Personal-Agent-Skills/archive/refs/heads/main.tar.gz | \
tar -xz --strip-components=1 -C ~/.gemini/config/plugins/personal-agent-skills
```

安装完成后，Antigravity 会自动发现 `~/.gemini/config/plugins/personal-agent-skills` 并加载全部规则与技能。

---

## 其他 Agent 怎么用（多宿主速查指南）

本仓库遵循开放的 **Agent Skills 标准**，不仅可用于 Antigravity，也可以直接在 Claude Code、Codex、Cursor、Gemini CLI、WorkBuddy 等主流 Agent 中使用。

### 一、技能（`exam-score-analysis`、`grill-me`、`grilling`）安装方式

#### 方式 1：一行通用命令（最省事，需目标电脑有 Node.js）

支持 **Claude Code、Codex、Cursor、Gemini CLI、Windsurf** 等 30+ 宿主，在终端运行：

```bash
# 安装仓库中的技能（运行时会让你勾选用哪些技能、装到哪些 Agent）
npx skills add https://github.com/DaDel7924/Personal-Agent-Skills
```

如果只想单独装 `grill-me`（记得连它依赖的 `grilling` 一起选）：

```bash
npx skills add https://github.com/DaDel7924/Personal-Agent-Skills --skill grill-me --skill grilling
```

#### 方式 2：不装命令行工具，直接手动复制文件夹

在 GitHub 网页点绿色按钮 **Code → Download ZIP** 下载解压，把里面 `skills/` 下的技能文件夹复制到对应 Agent 的技能目录即可：

| Agent | 全局技能目录（所有项目通用） | 单项目目录 |
| :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/config/plugins/personal-agent-skills/`（整包放进去）或 `~/.gemini/config/skills/` | `.agents/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Codex** | `~/.codex/skills/` | `.agents/skills/` |
| **Cursor** | `~/.cursor/skills/` | `.cursor/skills/` |
| **Gemini CLI** | `~/.gemini/skills/` | `.gemini/skills/` |
| **WorkBuddy 等图形化工具** | 在「技能管理 / 导入技能」里直接粘贴仓库地址，或导入解压后的单个技能文件夹 | — |

### 二、全局中文规则（`rules/AGENTS.md`）怎么给其他 Agent 用

技能目录各家基本通用，但**全局规则文件**每家名字不太一样。把仓库里 `rules/AGENTS.md` 的内容复制到对应位置即可：

- **Claude Code**：粘贴到 `~/.claude/CLAUDE.md`
- **Codex**：粘贴到 `~/.codex/AGENTS.md`
- **Gemini CLI / Antigravity**：粘贴到 `~/.gemini/GEMINI.md`（用 Antigravity 插件模式时会自动加载，无需手动复制）
- **Cursor**：打开 `Settings → Rules → User Rules` 粘贴进去

> **小提醒**：目前仓库根目录的 `exam-score-analysis/` 和 `skills/exam-score-analysis/` 各有一份，所以用 `npx skills add` 时如果看到两个同名的 `exam-score-analysis`，勾选其中一个即可；以后修改该技能时记得两边同步更新（或者等其他工具都切到 `skills/` 目录后，只留 `skills/` 里这一份维护会更省心）。
