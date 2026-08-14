# Codex Workspace Rules

一套可直接改写的 Codex 多项目工作区模板，用来把跨项目协作规则、单个项目的长期约束和不断变化的项目状态分开管理。

这不是 OpenAI 官方配置，也不是作者的完整个人配置。仓库只保留经过脱敏、适合公开复用的模板。

## 它解决什么问题

当你同时使用 Codex 做开发、科研和内容创作时，把所有偏好都写进一个全局文件，容易出现规则串台：科研项目开始提醒你做视频，内容项目又继承了不相关的实验要求。

这套模板把信息分成三层：

```text
全局 AGENTS.md
  所有项目都适用的协作与安全边界
      ↓
项目 AGENTS.md
  当前项目长期有效的目标、规则和验收方式
      ↓
项目总览.md
  当前状态、风险、决定、权威入口和下一步
```

具体脚稿、数据、实验记录和任务材料继续留在各自的阶段目录中。

## 仓库内容

```text
README.md
LICENSE
docs/
  public-global-rules-example.md
examples/
  project-agents-example.md
  project-overview-example.md
skills/
  init-codex-workspace/
    SKILL.md
    agents/openai.yaml
    assets/
```

- [全局规则示例](https://github.com/zzy-swimming/codex-workspace-rules/blob/main/docs/public-global-rules-example.md)：跨项目通用的协作与安全边界。
- [项目规则示例](https://github.com/zzy-swimming/codex-workspace-rules/blob/main/examples/project-agents-example.md)：复制为项目根目录的 `AGENTS.md`。
- [项目总览示例](https://github.com/zzy-swimming/codex-workspace-rules/blob/main/examples/project-overview-example.md)：记录动态状态，不把进度堆进规则文件。
- [初始化 Skill](https://github.com/zzy-swimming/codex-workspace-rules/tree/main/skills/init-codex-workspace)：引导 Codex 生成、合并并验证上述文件。

## 五分钟开始使用

### 1. 创建全局规则

Codex 默认从 `CODEX_HOME` 读取全局指令；未设置该变量时，默认目录是 `~/.codex`。

Windows PowerShell 中常见位置：

```powershell
$env:USERPROFILE\.codex\AGENTS.md
```

macOS 和 Linux 中常见位置：

```text
~/.codex/AGENTS.md
```

复制 `public-global-rules-example.md` 的内容，按自己的需要删改后，保存为这个 `AGENTS.md`。示例文件名本身不会被 Codex 自动加载。

如果全局目录中存在非空的 `AGENTS.override.md`，Codex 会优先使用它，而不是同目录下的 `AGENTS.md`。临时覆盖结束后应移除或改名。

### 2. 创建项目文件

在每个项目根目录放入：

```text
your-project/
  AGENTS.md
  项目总览.md
```

把 `examples/project-agents-example.md` 复制为 `AGENTS.md`，把 `examples/project-overview-example.md` 复制为 `项目总览.md`，再替换其中的占位内容。

### 3. 保持职责分离

- 跨项目都成立的偏好进入全局 `AGENTS.md`。
- 单个项目长期稳定的规则进入项目 `AGENTS.md`。
- 经常变化的进度、风险和下一步进入 `项目总览.md`。
- 任务细节、日志和结果进入阶段文档，不写进长期规则。

### 4. 启动新会话验证

在项目根目录启动一个新的 Codex 会话，然后询问：

```text
请列出本次会话加载的指令来源，并总结当前项目的目标、风险和下一步。不要修改文件。
```

再切换到另一个项目执行相同验证。成功标志是：

- 两个项目都继承相同的全局协作规则；
- 每个项目只读取自己的目标和状态；
- 项目专属规则不会出现在另一个项目中；
- Codex 能明确区分已读取事实与尚未验证的信息。

也可以参考 OpenAI 官方文档中的 CLI 验证方式：

```bash
codex --ask-for-approval never "Summarize the current instructions."
codex --cd subdir --ask-for-approval never "Show which instruction files are active."
```

## Codex 如何发现规则

根据 [OpenAI 官方 AGENTS.md 文档](https://developers.openai.com/codex/docs/agent-configuration/agents-md)：

- 全局层只读取第一个非空的 `AGENTS.override.md` 或 `AGENTS.md`。
- 项目层通常从 Git 根目录向当前工作目录逐层查找。
- 每层依次检查 `AGENTS.override.md`、`AGENTS.md` 和配置中的备用文件名，每个目录最多采用一份。
- 越靠近当前工作目录的规则越具体，会出现在合并指令链的后面。
- 合并内容默认受 `project_doc_max_bytes` 限制，默认值为 32 KiB。
- 指令链通常在新运行或新会话开始时重建；修改后应重新启动会话验证。

客户端和版本可能变化。涉及加载路径、配置字段和命令时，以当前官方文档为准。

## 使用初始化 Skill

仓库中的 `init-codex-workspace` 是一个可选 Skill。安装后可以这样说：

```text
使用 $init-codex-workspace，帮我为当前项目建立不会串台的规则和项目总览。
```

Skill 会先检查现有文件和作用域，再提出拟写入内容。它不会在未确认时覆盖已有规则，也不会把密码、令牌或其他项目的私密背景写入模板。

不安装 Skill 也不影响模板使用；手动复制两份示例文件即可。

## 常见问题

### 为什么规则没有生效？

确认文件名是 `AGENTS.md`，文件非空，当前目录属于预期项目，并检查上层目录是否存在 `AGENTS.override.md`。修改配置或规则后启动新会话。

### 为什么不同项目仍然串规则？

先检查是否把项目专属内容写进了全局文件，再检查 Codex 是否从错误的工作目录启动。项目目标、账号、数据路径和短期计划不应进入全局规则。

### 项目总览会自动更新吗？

不会。它是可维护的状态入口，不是数据库。应在目标、风险、权威文件或下一步发生实质变化时更新。

### 可以直接覆盖现有 AGENTS.md 吗？

不建议。先读取并合并现有规则，确认没有改变原本的安全、测试和交付约束，再写入并验证。

## 公开与隐私边界

公开仓库前检查是否意外包含密码、Token、API 密钥、Cookie、私钥、本机绝对路径、联系方式、未发布数据、录屏、日志、缓存或环境配置。

模板只负责组织协作上下文，不会自动隔离操作系统权限、账号、网络访问或真实数据。涉及不可逆操作和外部写入时，仍需使用对应工具的安全机制。

## License

本仓库使用 [MIT License](LICENSE)。
