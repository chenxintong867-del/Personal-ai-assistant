# Personal AI Assistant

一个用 Python 开发的命令行 Agent 原型。它通过 OpenAI Agents SDK 接入 DeepSeek API，根据自然语言任务调用文件工具，帮助用户查找和读取工作区里的文件。

## 已实现的功能

| 工具 | 功能 |
| --- | --- |
| 列出文件 | 查看 `workspace/` 顶层的文件名 |
| 搜索文件名 | 按关键词匹配文件名，忽略大小写 |
| 读取文件 | 读取工作区内 UTF-8 编码的 `.txt` 文件，返回正文或明确的错误提示 |

程序每次启动接收一个任务。终端中的 `TRACE` 用于查看 Agent 实际调用了哪些工具。

## 安装与运行

已验证环境为 Windows、Python 3.14.5、OpenAI Agents SDK 0.24.0。请在项目根目录打开 PowerShell。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

运行需要 DeepSeek API Key。程序从 `DEEPSEEK_API_KEY` 环境变量读取它。下面一行中的占位符请在本机替换，仅为当前 PowerShell 会话设置变量。已设置该环境变量时可跳过。

```powershell
$env:DEEPSEEK_API_KEY = "替换为自己的 DeepSeek API Key"
```

创建一份演示文件。如果文件已存在，下面的命令会保留原内容。

```powershell
New-Item -ItemType Directory -Path .\workspace -Force | Out-Null
if (-not (Test-Path .\workspace\demo_note.txt)) {
    "今天要完成 Agent 文件工具测试" | Set-Content .\workspace\demo_note.txt -Encoding utf8
}
.\.venv\Scripts\python.exe hello_world.py
```

看到「请输入任务」后，可以输入以下任意一个任务。每次演示新任务前重新启动程序。

- 请列出工作区内的所有文件。
- 请搜索文件名包含 `DEMO` 的文件，只列出匹配的文件名。
- 请读取 `demo_note.txt`，告诉我里面写了什么。

## 代码与测试

- `hello_world.py` 接收终端输入、配置模型并注册工具。
- `file_tools.py` 实现文件列表、读取和搜索逻辑。
- `test_file_tools.py` 使用 pytest 和临时目录验证文件工具。

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest test_file_tools.py -q
```

本地实测 10 条测试通过，覆盖正常读取、越界拒绝、文件不存在、拒绝目录、后缀限制、编码异常、文件列表、工作区缺失和文件名搜索。另在终端手动验证了 Agent 的列出文件、搜索和读取三个场景。

## 数据与使用范围

这是一个只读演示。读取工具会检查解析后的路径是否位于工作区内。任务文本、工具返回的文件名和被读取的内容可能发送给 DeepSeek API。演示请使用无敏感信息的文件，API Key 和个人工作区内容应留在本机。
