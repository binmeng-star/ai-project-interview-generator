# AI Project Interview Generator (AI 项目面试题生成器)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Cursor/Trae Skill](https://img.shields.io/badge/AI_IDE-Skill-blue.svg)](https://trae.ai)

[English](#english) | [中文](#chinese)

---

<a name="english"></a>
## 🇬🇧 English

**AI Project Interview Generator** is a powerful AI Skill for Trae/Cursor IDEs that transforms any codebase into a comprehensive, project-specific technical interview guide. It performs deep analysis of your project's architecture, identifies core modules, and generates 50+ high-quality interview questions tailored to your specific business logic and tech stack.

### 🚀 Core Capabilities

- **Deep Architecture Analysis**: Automatically identifies architectural patterns (MVC, DDD, Microservices), tech stacks, and system boundaries.
- **Anti-Rote Questioning**: Strictly forbids generic "textbook" questions. Every question is tied to specific modules, classes, or business logic found in your project.
- **Real-World Scenarios**: Generates complex "What if" scenarios (e.g., High Concurrency, Data Consistency, Crash Recovery) based on your actual implementation.
- **Logic-Based Answers**: Provides detailed reference answers explaining the *logic* and *design trade-offs* without leaking source code.
- **Direct AI Integration**: Seamlessly integrates with the IDE's AI (GPT-4/Claude) to generate the guide in one click.

### 📦 Installation & Usage

1.  **Clone the Skill**:
    ```bash
    cd ~/.cursor/skills/  # or your IDE's skill directory
    git clone https://github.com/binmeng-star/ai-skills.git
    ```

2.  **Generate Interview Guide**:
    Open the terminal in your IDE and run:
    ```bash
    # Generate for the current project
    python scripts/generate_interview.py
    
    # Generate for a specific path with Chinese output
    python scripts/generate_interview.py "D:\path\to\your\project" --lang cn
    ```

3.  **Interact**:
    The script will analyze the project and prompt the AI to act as a Senior Interviewer. The AI will then output the complete interview guide directly in the chat window.

### 🎯 Sample Output

*   **Q**: "In `OrderService`, how do you handle the circular dependency with `PaymentService`?"
*   **Q**: "Your `BigDataExporter` uses a thread pool. How is it isolated from the main web container threads to prevent starvation?"
*   **Q**: "The `consume_record` table has 10M+ rows. How is your sharding strategy in `MyBatis` configuration designed to handle this?"

---

<a name="chinese"></a>
## 🇨🇳 中文

**AI Project Interview Generator (AI 项目面试题生成器)** 是一款专为 Trae/Cursor 等 AI IDE 设计的强大 Skill。它能将任何代码仓库转化为一份深度定制的、基于项目实战的技术面试指南。通过深度分析项目架构与核心模块，它能自动生成 50+ 道紧贴业务逻辑的高质量面试题。

### 🚀 核心能力

- **深度架构分析**: 自动识别架构模式（MVC, DDD, 微服务）、技术栈组合及核心业务模块。
- **拒绝八股文**: 严禁生成“TCP/UDP 区别”等通用问题。所有问题必须引用项目中的具体类、服务或业务逻辑（如：“`OrderService` 中的事务传播机制是如何设计的？”）。
- **真实业务场景**: 基于项目代码生成高并发、数据一致性、容灾降级等高阶场景题。
- **逻辑导向答案**: 提供详细的参考答案，重点解释架构设计与逻辑权衡，绝不直接贴源码。
- **一键生成**: 与 IDE 内置 AI（如 GPT-4, Claude 3.5）无缝集成，一键生成完整面试题库。

### 📦 安装与使用

1.  **安装 Skill**:
    ```bash
    cd ~/.cursor/skills/  # 或您 IDE 的 skill 目录
    git clone https://github.com/binmeng-star/ai-skills.git
    ```

2.  **生成面试指南**:
    在 IDE 终端中运行：
    ```bash
    # 为当前打开的项目生成
    python scripts/generate_interview.py
    
    # 为指定路径的项目生成中文面试题
    python scripts/generate_interview.py "D:\你的项目路径" --lang cn
    ```

3.  **获取结果**:
    脚本会自动分析项目，并指示 AI 扮演高级面试官。AI 将在对话窗口中直接输出完整的面试指南。

### 🎯 题目示例

*   **Q**: "在 `AccountAlyService` 中，你是如何处理账户余额扣减的并发问题的？乐观锁的具体实现逻辑是什么？"
*   **Q**: "`BigDataExcelExporter` 导出任务耗时较长，你是如何设计线程池隔离策略以避免拖垮主业务的？"
*   **Q**: "项目中引入了 Zookeeper，在 `IRptStationRpcService` 的服务注册与发现中，它是如何保证高可用的？"

### 📄 License

MIT License

---

### 📦 Installation (安装)

```bash
# Clone directly into your Cursor skills directory
cd ~/.cursor/skills/
git clone https://github.com/cursor-skills/ai-project-interview-generator.git
```

### 📄 License

MIT License
