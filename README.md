# Personal-Agent-Skills

个人跨设备 Agent 技能与 **Google Antigravity** 插件包。每个技能遵循开放 Agent Skills 标准（`SKILL.md`），可直接用于 Antigravity、Claude Code、Codex、Cursor、Gemini CLI 等宿主。

## 内置内容

- **全局规则 (`rules/AGENTS.md`)**：
  - 全局中文交互偏好（回复、说明、工具摘要与确认提示一律使用中文）。
  - 跨 AI 中央知识库入口指针（Google Drive「AI工作知识库」目录 ID 与 `INDEX.md` / `COLLAB_RULES.md` 精确 File ID）。
- **内置技能 (`skills/`)**：
  - `grill-me` / `grilling`（来自 [`mattpocock/skills`](https://github.com/mattpocock/skills)）：多轮设计树深度访谈，帮你收敛方案决策。
  - `reframe`（来自 Lauren Tan / `@poteto` 的 [`pstack`](https://github.com/backnotprop/pstack)）：从你的真实文件与模糊描述出发，辨析问题并补齐 8–12 个专业术语与相鄰领域类比，重写需求描述。默认 `disable-model-invocation: true`，需手动触发 `/reframe`。
  - `sharpen`（来自 Lauren Tan / `@poteto` 的 [`pstack`](https://github.com/backnotprop/pstack)）：让任务“更深而不是更大”，补齐顶尖专家视角、原始材料、专业工具与外部独立验收标准，再重写提示词。默认 `disable-model-invocation: true`，需手动触发 `/sharpen`。

> **变更说明（v1.1.0）**：
> - 已移除原有的两份重复 `exam-score-analysis` 技能（根目录与 `skills/` 副本）。高三成绩分析与阅卷规范统一以 Google Drive 中央知识库 `04_阅卷与学情分析/WORKFLOW.md` 与对应项目 `HANDOFF.md` 为唯一权威源，避免本地双轨与口径冲突。
> - 已同步本地 `rules/AGENTS.md` 中的「跨 AI 中央知识库入口（指针）」。
> - 新增 `reframe` 与 `sharpen`（保留原英文 `SKILL.md` 核心指令）。

## 目录结构

```text
Personal-Agent-Skills/
├── plugin.json
├── README.md
├── assets/
│   └── logo.png
├── rules/
│   └── AGENTS.md
└── skills/
    ├── grill-me/SKILL.md
    ├── grilling/SKILL.md
    ├── reframe/SKILL.md
    └── sharpen/SKILL.md
```

## 在新设备 / 其他账户下安装为 Antigravity 插件

### 方式一：使用 Antigravity CLI（已安装 `agy` 时）

```bash
agy plugin install https://github.com/DaDel7924/Personal-Agent-Skills
```

### 方式二：无需 `git` / `agy`（macOS / Linux 通用）

```bash
mkdir -p ~/.gemini/config/plugins/personal-agent-skills && \
curl -fsSL https://github.com/DaDel7924/Personal-Agent-Skills/archive/refs/heads/main.tar.gz | \
tar -xz --strip-components=1 -C ~/.gemini/config/plugins/personal-agent-skills
```

## 其他 Agent 安装方式

### 一行通用命令（需 Node.js）

```bash
npx skills add https://github.com/DaDel7924/Personal-Agent-Skills
```

### 手动复制

将 `skills/` 下的技能目录复制到对应宿主的技能目录即可（如 `~/.claude/skills/`、`~/.codex/skills/`、`~/.cursor/skills/`、`~/.gemini/skills/`）；全局规则按需粘贴 `rules/AGENTS.md` 内容到各宿主对应规则文件。
