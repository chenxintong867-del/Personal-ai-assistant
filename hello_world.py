import asyncio

import os

from file_tools import list_workspace_files, read_workspace_file,search_workspace_file

from agents import (
    Agent, 
    Runner,
    function_tool,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    set_tracing_disabled,
)

set_tracing_disabled(True)

def get_file_list_message() -> str:
    try:
        files = list_workspace_files()
        return str(files)

    except FileNotFoundError:
        return "文件列表获取失败： 工作区不存在"

@function_tool
def list_files_tool() -> str:
    """列出 workspace 文件夹中的文件名，不修改文件。"""
    print("TRACE:文件列表工具已执行")
    return get_file_list_message()

@function_tool
def read_file_tool(filename: str) -> str:
    """读取workspace中指定的 .txt文件, 返回文件内容或错误提示。"""
    print("TRACE:文件读取工具已执行")
    return read_workspace_file(filename)

@function_tool
def search_file_tool(keyword: str) -> list[str]:
    """根据关键词搜索workspace中的文件名,忽略大小写。"""
    print("TRACE:文件搜索工具已执行")
    return search_workspace_file(keyword)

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
        tools=[list_files_tool, read_file_tool, search_file_tool],
        instructions="通过工具获取文件信息，而不是猜测",
    )

    user_input = input("请输入任务：").strip()

    if not user_input:
        print("任务不能为空")
        return

    result = await Runner.run(agent, user_input)
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())