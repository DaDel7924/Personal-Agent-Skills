# 全局语言偏好

- 所有对话回复、解释、代码说明、计划文档与总结一律使用中文。
- 调用工具、执行命令时的任务摘要（如 `toolSummary`）、状态提示以及向用户发起确认或提问（含选项与说明）时，也一律使用中文。

# 跨 AI 中央知识库入口（指针）

- 共享协作规范的唯一权威源位于 Google Drive「AI工作知识库」（目录 ID：`1XNeDpcOU7ZsfznvriEzw0c2K_rqBbZK3`）。
- 涉及教学备课、命题组卷、互动课件、阅卷与学情分析、视频创作或跨 AI 交接任务时，先按 File ID 读取 `INDEX.md`（`17Aps8JX_dGmMkzAsi8ZFzoF0IRK3fOwb`），再按需读取 `COLLAB_RULES.md`（`1Fl5PfPtT7KYtvfWK9vmy4RZhIzQ_zM1A`）与对应 `WORKFLOW.md`。
- 避免对知识库根目录执行递归 `tree` 查询；优先按 `INDEX.md` 中登记的 File ID 精准读取，减少 Drive API 限流。
- 仅在用户明确授权时写入或更新 Drive 文件；无法读取最新云端内容时如实说明，不声称已读取。
