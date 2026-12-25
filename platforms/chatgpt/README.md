# Task Compass（任务罗盘）0.1.0

私人技能组合包，不是两位上游作者发布的官方 ChatGPT 插件。

## 技能与来源

- Reframe：Lauren Tan (@poteto)，[pstack / reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)，源文件 Git blob SHA-1：57a219851a939cfb1ee46ed74b20a5196a983539。与原私人插件及已核查的上游内容逐字节一致。
- Sharpen：Lauren Tan (@poteto)，[pstack / sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md)，源文件 Git blob SHA-1：2a03402b704012a626e9351b4db9c05cfd3afd20。与原私人插件及已核查的上游内容逐字节一致。
- Grill Me：Matt Pocock，[grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) 与 [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)。保留原私人插件的兼容入口、非阻塞调查和子 Agent 不可用时的直接调查机制；仅在结束条件中加入上游当前的 “every fact looked up”。上游 grilling Git blob SHA-1：bfbc297f16d840487f8682b91d40cd8004b1f8ce。合并版是经用户批准的兼容增强版，并非完全原样的上游版本。
- Task Compass：新增加的独立轻量调度技能，只管理分流、阶段衔接和确认门槛。

完整 MIT 许可与各自版权声明见 LICENSE。

## 使用

选择 Task Compass 后直接给出任务及原始材料，例如：

- “请使用 Task Compass 按需分析：我想做一个离子晶体互动课件。”
- “只使用 Reframe：帮我重新梳理下列需求。”
- “只使用 Grill Me：与我分轮审视这个方案。”
- “只使用 Sharpen：深化已经确认的任务书。”
- “请依次使用 Reframe、Grill Me 和 Sharpen，最终由我确认后再执行。”

单独指定技能时不调用其他技能。复杂任务可以按需选择组合。Grill Me 等待每轮答复，不能跳过确认。在确认之前，允许只读核实资料，不允许擅自开始执行。对于用户已明确要求执行的简单任务，可跳过所有前置技能。

## 安装与兼容

本包不含 MCP 服务器、外部运行时或额外账号依赖。适用支持 Agent Skills 私人插件的 ChatGPT/Codex 客户端；技能是否自动出现在新会话及各台电脑需在实际客户端验证。原有独立插件可以继续保留作为回退方案。
