# Usage Guide / 使用指南

[English](#english) | [中文](#chinese)

---

<a name="english"></a>
## 🇬🇧 English

### Getting Started

1.  **Installation**: Clone this repository into your local `.cursor/skills/` or `.trae/skills/` directory (or wherever you manage your Context/Skills).
2.  **Configuration**: Edit `skill.yaml` to set your preferences if supported by your client.

### Commands & Workflow

#### Step 1: Project Analysis
This command scans the current directory and generates a project summary. It uses `scripts/analyze_project.py` to identify file types and key configuration files.

**Run in Terminal:**
```bash
python scripts/analyze_project.py .
```

**Example Output:**
```json
{
  "projectType": "Web Application",
  "languages": ["Java", "JavaScript"],
  "frameworks": ["Spring Boot", "React"],
  ...
}
```

#### Step 2: Generate Interview Questions
Copy the JSON output from Step 1 and paste it into your AI Chat window along with the content of `prompts/generate_interview.prompt.md`.

**Prompt Usage:**
> "I have analyzed my project. Here is the summary: [PASTE JSON]. Please generate an interview guide using the following instructions: [PASTE PROMPT CONTENT]"

### Advanced Usage

#### Customizing Prompts
You can modify the prompts in the `prompts/` directory to change the tone or focus of the questions. For example, edit `prompts/generate_interview.prompt.md` to add specific questions about your company's tech stack.

#### Adding New Languages
The analysis script (`scripts/analyze_project.py`) currently supports common languages. To add support for a new language, simply add its file extension and key configuration file (e.g., `mix.exs` for Elixir) to the script.

#### Using with Different Clients
- **Cursor**: Use `@Skill` or `@Codebase` features to reference these files.
- **Trae**: Use the Context management to include the `prompts` folder.
- **VS Code / Copilot**: Open the prompt file and the analysis output in your editor tabs so the context is available to the model.

---

<a name="chinese"></a>
## 🇨🇳 中文

### 快速开始

1.  **安装**: 将本仓库克隆到你的本地 `.cursor/skills/` 或 `.trae/skills/` 目录（或你管理 Context/Skills 的任何位置）。
2.  **配置**: 如果你的客户端支持，可以编辑 `skill.yaml` 来设置首选项。

### 命令与工作流

#### 第一步：项目分析
此命令扫描当前目录并生成项目摘要。它使用 `scripts/analyze_project.py` 来识别文件类型和关键配置文件。

**在终端运行:**
```bash
python scripts/analyze_project.py .
```

**示例输出:**
```json
{
  "projectType": "Web Application",
  "languages": ["Java", "JavaScript"],
  "frameworks": ["Spring Boot", "React"],
  ...
}
```

#### 第二步：生成面试题
复制第一步生成的 JSON 输出，并将其连同 `prompts/generate_interview.prompt.md` 的内容一起粘贴到你的 AI 聊天窗口中。

**Prompt 使用方式:**
> "我已经分析了我的项目。这是摘要信息：[粘贴 JSON]。请根据以下指令生成面试指南：[粘贴 PROMPT 内容]"

### 高级用法

#### 自定义提示词
你可以修改 `prompts/` 目录中的提示词，以更改问题的语气或侧重点。例如，编辑 `prompts/generate_interview.prompt.md` 以添加有关你公司特定技术栈的问题。

#### 添加新语言支持
分析脚本 (`scripts/analyze_project.py`) 目前支持常见语言。要添加对新语言的支持，只需将该语言的文件扩展名和关键配置文件（例如 Elixir 的 `mix.exs`）添加到脚本中即可。

#### 在不同客户端中使用
- **Cursor**: 使用 `@Skill` 或 `@Codebase` 功能引用这些文件。
- **Trae**: 使用上下文管理 (Context management) 包含 `prompts` 文件夹。
- **VS Code / Copilot**: 在编辑器标签页中打开 prompt 文件和分析输出，以便模型可以读取上下文。
