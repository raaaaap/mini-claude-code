"""Mini Claude Code 使用示例"""

import asyncio
from mini_claude.agent import Agent
from mini_claude.tools import check_permission
from mini_claude.memory import save_memory, list_memories
from mini_claude.frontmatter import parse_frontmatter, format_frontmatter


async def basic_chat():
    """基本对话示例"""
    agent = Agent(
        model="claude-sonnet-4-6",
        api_key="your-api-key",
        permission_mode="bypassPermissions",
    )

    await agent.chat("读取当前目录的文件列表")

    usage = agent.get_token_usage()
    print(f"Token 用量: {usage['input']} 输入 / {usage['output']} 输出")


async def interactive_with_confirm():
    """带确认回调的交互示例"""

    async def confirm_fn(message: str) -> bool:
        print(f"需要确认: {message}")
        return input("允许执行？(y/n): ").lower().startswith("y")

    agent = Agent(
        model="claude-sonnet-4-6",
        api_key="your-api-key",
        permission_mode="default",
    )
    agent.set_confirm_fn(confirm_fn)

    await agent.chat("帮我创建一个 hello.py 文件")


async def openai_backend():
    """使用 OpenAI 兼容后端"""
    agent = Agent(
        model="gpt-4o",
        api_base="https://api.openai.com/v1",
        api_key="your-openai-api-key",
        permission_mode="bypassPermissions",
    )

    await agent.chat("解释一下什么是 Agent Loop")


def memory_example():
    """记忆系统使用示例"""
    filename = save_memory(
        name="项目偏好",
        description="用户的项目开发偏好",
        type="user",
        content="用户偏好使用 Python 开发，喜欢类型注解和 dataclass",
    )
    print(f"已保存记忆: {filename}")

    memories = list_memories()
    for m in memories:
        print(f"  [{m.type}] {m.name} — {m.description}")


def frontmatter_example():
    """Frontmatter 解析示例"""
    content = """---
name: commit
description: 生成 Git 提交信息
type: skill
---

根据当前 git diff 生成规范的提交信息。"""

    result = parse_frontmatter(content)
    print(f"元数据: {result.meta}")
    print(f"正文: {result.body}")

    formatted = format_frontmatter(result.meta, result.body)
    print(f"格式化后:\n{formatted}")


def permission_example():
    """权限检查示例"""
    perm = check_permission("read_file", {"file_path": "main.py"}, mode="default")
    print(f"读取文件: {perm}")

    perm = check_permission("run_shell", {"command": "rm -rf /"}, mode="default")
    print(f"危险命令: {perm}")

    perm = check_permission("write_file", {"file_path": "new_file.py"}, mode="plan")
    print(f"计划模式下写入: {perm}")


if __name__ == "__main__":
    print("=== Frontmatter 示例 ===")
    frontmatter_example()

    print("\n=== 权限检查示例 ===")
    permission_example()

    print("\n=== 记忆系统示例 ===")
    memory_example()

    print("\n=== 异步示例（需要 API Key）===")
    print("取消注释以下代码并填入 API Key 后运行:")
    print("asyncio.run(basic_chat())")
