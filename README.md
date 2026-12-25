# Personal-Agent-Skills

个人跨设备 Agent 技能与 **Google Antigravity** 插件包。每个技能遵循开放 Agent Skills 标准（`SKILL.md`），可直接用于 Antigravity、Claude Code、Codex、Cursor、Gemini CLI 等宿主。

## 内置内容

- **全局规则 (`rules/AGENTS.md`)**：
  - 全局中文交互偏好（回复、说明、工具摘要与确认提示一律使用中文）。
  - 跨 AI 中央知识库入口指针（Google Drive「AI工作知识库」目录 ID 与 `INDEX.md` / `COLLAB_RULES.md` 精确 File ID）。
- **内置技能 (`skills/`)**：
  - `task-compass`：按需选择 Reframe、Grill Me 和 Sharpen；可单独调用、组合或跳过，只有必要时进行分轮决策与任务深化。
  - `grill-me` / `grilling`（来自 [`mattpocock/skills`](https://github.com/mattpocock/skills)）：多轮设计树深度访谈，帮你收敛方案决策。兼容增强版：保留非阻塞事实调查，访谈结束前核实全部必要事实；`grill-me` 入口只引用 `grilling` 的唯一核心。
  - `reframe`（来自 Lauren Tan / `@poteto` 的 [`pstack`](https://github.com/backnotprop/pstack)）：从你的真实文件与模糊描述出发，辨析问题并补齐 8–12 个专业术语与相鄰领域类比，重写需求描述。默认 `disable-model-invocation: true`，需手动触发 `/reframe`。
  - `sharpen`（来自 Lauren Tan / `@poteto` 的 [`pstack`](https://github.com/backnotprop/pstack)）：让任务“更深而不是更大”，补齐顶尖专家视角、原始材料、专业工具与外部独立验收标准，再重写提示词。默认 `disable-model-invocation: true`，需手动触发 `/sharpen`。

> **变更说明（v1.2.0）**：
> - 新增 `task-compass` 按需调度；与 ChatGPT/Codex Task Compass V0.1.0 的阶段逻辑对齐，仅适配 Antigravity 组件路径和加载机制。
> - Reframe、Sharpen 原始指令完全不变。Grilling 保留原非阻塞调查，新增上游结束前核实全部事实要求；Grill Me 改为引用唯一核心，保留子 Agent 不可用时直接调查的兼容处理。
> - 保留现有全局规则、知识库指针、插件名称和安装入口；更新版本与验收说明；补充第三方 MIT 许可。

> **变更说明（v1.1.0）**：
> - 已移除原有的两份重复 `exam-score-analysis` 技能（根目录与 `skills/` 副本）。高三成绩分析与阅卷规范统一以 Google Drive 中央知识库 `04_阅卷与学情分析/WORKFLOW.md` 与对应项目 `HANDOFF.md` 为唯一权威源，避免本地双轨与口径冲突。
> - 已同步本地 `rules/AGENTS.md` 中的「跨 AI 中央知识库入口（指针）」。
> - 新增 `reframe` 与 `sharpen`（保留原英文 `SKILL.md` 核心指令）。

## 目录结构

```text
Personal-Agent-Skills/
├── plugin.json
├── README.md
├── THIRD_PARTY_LICENSES.md
├── assets/
│   └── logo.png
├── rules/
│   └── AGENTS.md
└── skills/
    ├── grill-me/SKILL.md
    ├── grilling/SKILL.md
    ├── reframe/SKILL.md
    ├── sharpen/SKILL.md
    └── task-compass/SKILL.md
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


## Task Compass 使用方式

- `/task-compass`：根据任务的实际需要自动分流，并说明选择；简单明确的已授权任务可以跳过前置技能。
- `/reframe`：需求模糊，需明确专业概念与边界。
- `/grill-me`：对待定决策开展分轮访谈，事实由 AI 核实，决策由用户确认。
- `/sharpen`：已确认需求的执行方法、工具、验证与验收深化。
- 全新复杂项目且同时需要三个阶段时：Reframe → Grill Me（等待每轮回答及共识确认）→ Sharpen → 最终确认 → 执行。

明确指定一个技能时，不擅自增加其他阶段。已有决定不得被后续技能重新解释或推翻。实际执行前遵守现有确认边界；不得以技能为由擅自更新中央知识库。

## ChatGPT/Codex 与 Antigravity 的共同维护

- 本仓库作为双方共享的技能源码权威源（SSOT）；`skills/reframe/SKILL.md`、`skills/sharpen/SKILL.md`、`skills/grilling/SKILL.md` 为核心指令，`skills/task-compass/SKILL.md` 为调度入口。ChatGPT/Codex 私人插件是部署副本，仅允许必要的平台加载路径与元数据差异；Antigravity 不重复维护 Grilling 核心。
- 版本对应：Antigravity 本包 V1.2.0 ↔ ChatGPT/Codex Task Compass V0.1.0（相同核心技能与调度方案）。GitHub 仓库更新不会自动刷新私人 ChatGPT 插件；最终交付方须分别更新、回读并验证两端版本，未实际安装测试的端标记为待验。
- 任一方修改前先读取当前 `main` 的版本、技能及更新记录，核实上游变更，明确范围、差异和风险；未经用户确认不得升级、覆盖已确认核心指令或修改全局规则。每次由一方负责写入并提交，另一方可独立复核；避免并发写入、重复源码、重复 HANDOFF。
- 源码更新须保留原作者归属与完整许可（见 [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)）；修改完成后复核实际文件、路径、版本、确认门槛和兼容性。未同步部署的差异应明确说明，不能声称双端已一致。
- 教学资料、学生信息及项目交接档案仍由原中央知识库管理；不得在本仓库新增学生信息、凭据或其他非必要私密数据。除非用户另行授权，不修改中央知识库文件，也不改变仓库可见性。
