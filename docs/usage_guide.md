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
Run the generation script. It will automatically analyze the project and prompt the AI to generate a detailed interview guide.

**Run in Terminal:**
```bash
# Default (English, Current Directory)
python scripts/generate_interview.py

# Specify Path & Language (Chinese)
python scripts/generate_interview.py "path/to/project" --lang cn
```

**New Feature: Project-Logic Binding**
The generator now enforces a "Anti-Rote" rule.
- **Old Style**: "Explain Spring Bean Lifecycle."
- **New Style**: "In `OrderService`, how does `@PostConstruct` handle the initialization of the `PaymentClient`?"

### Advanced Usage

#### Customizing Prompts
You can modify `prompts/auto_interview.prompt.md` to adjust the generation rules.
- **Anti-Rote Rule**: We explicitly forbid generic questions.
- **Code-Free Answers**: We enforce answers that explain logic without leaking source code.

#### Adding New Languages
The analysis script (`scripts/project_summary.py`) currently supports common languages. To add support for a new language, modify the `LANGUAGE_MAP` dictionary in the script.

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
运行生成脚本。它会自动分析项目，并提示 AI 生成详细的面试指南。

**在终端运行:**
```bash
# 默认（英文，当前目录）
python scripts/generate_interview.py

# 指定路径和语言（中文）
python scripts/generate_interview.py "项目路径" --lang cn
```

**新特性：项目逻辑绑定**
生成器现在强制执行“反八股文”规则。
- **旧风格**: "请解释 Spring Bean 生命周期。"
- **新风格**: "在 `OrderService` 中，`@PostConstruct` 是如何处理 `PaymentClient` 的初始化依赖的？"

### 高级用法

#### 自定义提示词
你可以修改 `prompts/auto_interview.prompt.md` 来调整生成规则。
- **反八股规则**: 我们明确禁止通用问题。
- **无代码答案**: 我们强制要求答案解释逻辑，而不泄露源代码。

#### 添加新语言支持
分析脚本 (`scripts/project_summary.py`) 目前支持常见语言。要添加对新语言的支持，请修改脚本中的 `LANGUAGE_MAP` 字典。

#### 在不同客户端中使用
- **Cursor**: 使用 `@Skill` 或 `@Codebase` 功能引用这些文件。
- **Trae**: 使用上下文管理 (Context management) 包含 `prompts` 文件夹。
- **VS Code / Copilot**: 在编辑器标签页中打开 prompt 文件和分析输出，以便模型可以读取上下文。
