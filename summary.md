# Project Analysis: ai-project-interview-generator

## 📊 Stats
- **Total Files**: 21
- **Primary Language**: Markdown

## 🛠 Technology Stack
- **Languages**: Markdown, Python, YAML
- **Frameworks/Tools**: 

## 🏗 Architectural Modules

## 📄 Key Configuration Files
### README.md
```
# AI Project Interview Generator (AI 项目面试题生成器)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Cursor Skill](https://img.shields.io/badge/Cursor-Skill-blue.svg)](https://cursor.sh)
[![Marketplace](https://img.shields.io/badge/Marketplace-Ready-green.svg)](https://cursor.sh)

[English](#english) | [中文](#chinese)

---

<a name="english"></a>
## 🇬🇧 English

**AI Project Interview Generator** is a professional Cursor Skill designed to transform any codebase into a comprehensive technical interview guide. It automatically analyzes project architecture, identifies core modules, and generates scenario-based interview questions without exposing source code.

### 🚀 Core Capabilities

- **Architecture Analysis**: Automatically identifies architectural patterns (MVC, DDD, Microservices) and system boundaries.
- **Tech Stack Detection**: Deep scanning of languages, frameworks, databases, and infrastructure tools.
- **Business Logic Mapping**: Infers critical business workflows (e.g., Checkout Flow, User Auth) from code structure.
- **Scenario Generation**: Creates realistic "What if" scenarios based on actual project implementation.
- **No-Code Output**: Generates questions and standard answers that discuss concepts, not code lines, ensuring security and focus.

### 💻 Supported Languages & Frameworks

- **Backend**: Java (Spring Boot), Python (Django/FastAPI), Go (Gin/Echo), Node.js (Express/NestJS), Rust, C++, PHP (Laravel).
- **Frontend**: React, Vue, Angular, Svelte.
- **Infrastructure**: Docker, Kubernetes, Terraform.

### 📖 Usage

1.  **Install**: Clone this repository into your `.cursor/skills/` directory.
2.  **Analyze**: Run the analysis script to generate a project summary.
3.  **Generate**: Use the provided prompts in Cursor Chat to create the interview guide.

### 💡 Examples

You can interact with this skill using natural language commands in Cursor Chat:

#### 1. Full Project Analysis & Question Generat
... (truncated)
```

### skill.yaml
```yaml
name: ai-project-interview-generator
version: 1.2.0
description: A Universal AI Skill to analyze code repositories and generate technical interview questions based on project architecture and business logic. Compatible with Cursor, Trae, and other LLM clients.
author: Cursor Skill Engineer
license: MIT
repository: https://github.com/cursor-skills/ai-project-interview-generator
keywords:
  - interview-questions
  - code-analysis
  - system-design
  - architecture-review
  - hiring-automation
  - cursor-skill
  - trae-skill

environment:
  runtime: python >= 3.9
  dependencies:
    # Minimal dependencies for core logic
    # - langchain (optional, for advanced usage)
    # - openai (optional, if running LLM via script)

inputs:
  - name: repository_path
    type: string
    description: Local path or remote URL of the code repository
    required: true
  - name: focus_areas
    type: list
    description: Specific modules or files to focus on
    required: false
  - name: language
    type: string
    description: Output language for the interview questions (e.g., English, Chinese)
    default: English

outputs:
  - name: analysis_report
    type: markdown
    description: Comprehensive project analysis report
  - name: interview_questions
    type: json
    description: Structured list of interview questions and answers

capabilities:
  - name: project-type-identification
    description: Automatically identifies if the project is a web app, CLI, library, microservice, etc.
  - name: tech-stack-detection
    description: Detects languages, frameworks, databases, and key libraries.
  - name: architecture-analysis
    description: Analyzes data flow, component interactions, and design patterns.
  - name: core-module-extraction
    description: Identifies the most critical business logic modules.
  - name: business-process-mapping
    description: Maps out key business workflows implemented in code.

commands:
  - name: analyze
    description: Run full project analysis
... (truncated)
```

