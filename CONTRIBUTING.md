# 贡献指南

感谢你对 Mini Claude Code 项目的关注！本文档将指导你如何参与项目贡献。

## 如何贡献

### 报告 Bug

1. 在 GitHub Issues 中搜索是否已有相同问题
2. 如果没有，创建新 Issue，包含以下信息：
   - 问题描述
   - 复现步骤
   - 期望行为
   - 实际行为
   - Python 版本和操作系统
   - 相关日志或错误信息

### 提出新功能

1. 在 GitHub Issues 中描述你的功能需求
2. 说明使用场景和预期效果
3. 等待维护者反馈后再开始开发

### 提交代码

#### 开发环境搭建

```bash
# 克隆仓库
git clone https://github.com/your-username/mini-claude-code.git
cd mini-claude-code

# 创建虚拟环境
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows
# source .venv/bin/activate  # Linux/macOS

# 安装开发依赖
pip install -e .
pip install pytest pytest-asyncio
```

#### 代码规范

- 遵循 PEP 8 代码风格
- 使用类型注解（Type Hints）
- 函数和类添加 docstring
- 每个模块顶部添加模块说明 docstring
- 保持代码简洁，避免过度工程

#### 提交规范

提交信息格式：

```
<类型>: <简短描述>

<详细说明（可选）>
```

类型包括：
- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具变更

示例：

```
feat: 添加 web_fetch 工具的超时配置

允许用户通过环境变量配置 web_fetch 的请求超时时间
```

#### Pull Request 流程

1. Fork 本仓库
2. 创建功能分支：`git checkout -b feat/your-feature`
3. 编写代码和测试
4. 确保所有测试通过：`pytest tests/ -v`
5. 提交代码：`git commit -m "feat: 添加新功能"`
6. 推送分支：`git push origin feat/your-feature`
7. 创建 Pull Request

#### 代码审查

- PR 需要至少一位维护者审查通过
- 确保代码风格一致
- 新功能需要包含测试用例
- 修复 Bug 需要包含回归测试

## 项目结构

```
mini_claude/
├── agent.py        # Agent 核心循环
├── tools.py        # 工具定义与执行
├── ui.py           # 终端 UI
├── prompt.py       # 系统提示词
├── session.py      # 会话管理
├── memory.py       # 记忆系统
├── skills.py       # 技能系统
├── subagent.py     # 子 Agent
├── mcp_client.py   # MCP 客户端
└── frontmatter.py  # Frontmatter 解析
```

## 开发建议

### 添加新工具

1. 在 `tools.py` 的 `tool_definitions` 列表中添加工具定义
2. 实现工具执行函数（如 `_my_tool`）
3. 在 `execute_tool` 函数的 `handlers` 字典中注册
4. 如果工具是并发安全的，添加到 `CONCURRENCY_SAFE_TOOLS` 集合
5. 编写测试用例

### 添加新权限模式

1. 在 `tools.py` 的 `check_permission` 函数中添加新模式逻辑
2. 在 `__main__.py` 的 `_resolve_permission_mode` 中添加命令行参数映射
3. 更新文档

### 添加 MCP 服务器支持

无需修改代码，只需在 `.claude/settings.json` 或 `.mcp.json` 中配置即可。

## 社区准则

- 尊重所有贡献者
- 建设性的讨论和反馈
- 专注于改进项目
- 遵循开源最佳实践
