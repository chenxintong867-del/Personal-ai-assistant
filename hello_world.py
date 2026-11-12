import asyncio

import os

from file_tools import list_workspace_files

from agents import (
    Agent, 
    Runner,
    function_tool,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    set_tracing_disabled,
)

set_tracing_disabled(True)

@function_tool
def list_files_tool() -> list[str]:
    """列出 workspace 文件夹中的文件名，不修改文件。"""
    print("TRACE:文件列表工具已执行")
    return list_workspace_files()

async def main():
    client = AsyncOpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],     #证明你有权限使用 DeepSeek API。
        base_url="https://api.deepseek.com",        #告诉程序应该连接哪个服务地址。
    )

    model = OpenAIChatCompletionsModel(
        model="deepseek-flash",                     #指定这次要使用哪个 AI 模型。
        openai_client=client,                       #保存了连接模型服务所需的配置。
    )

    agent = Agent(
        name="Assistant",
        model=model,
        tools=[list_files_tool],
        instructions="通过工具获取文件信息，而不是猜测",
    )

    result = await Runner.run(agent, "请查看 workspace 文件夹中有哪些文件，并告诉我数量")
    print(result.final_output)
    # Function calls itself,
    # Looping in smaller pieces,
    # Endless by design.


if __name__ == "__main__":
    asyncio.run(main())