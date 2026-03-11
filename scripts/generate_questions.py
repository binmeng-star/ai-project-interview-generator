import json
import os
import argparse
import sys

# Add current directory to path to allow imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from project_summary import generate_summary, format_as_markdown

def load_prompt(prompt_path):
    try:
        with open(prompt_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error loading prompt: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Generate interview questions prompt based on project analysis.")
    parser.add_argument("path", nargs="?", default=".", help="Path to the project root directory")
    parser.add_argument("--lang", default="en", choices=["en", "cn"], help="Target language (en/cn)")
    parser.add_argument("--output", "-o", help="Output file path for the final prompt")
    
    args = parser.parse_args()
    
    # 1. Generate or Load Project Summary
    print("Generating project summary...")
    summary = generate_summary(args.path)
    summary_md = format_as_markdown(summary)
    
    # 2. Load the Interview Prompt Template
    # Assuming the script is in scripts/ and prompts are in prompts/
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prompt_path = os.path.join(base_dir, "prompts", "generate_interview.prompt.md")
    
    prompt_template = load_prompt(prompt_path)
    
    # 3. Construct the Final Prompt
    target_lang_instruction = ""
    if args.lang == "cn":
        target_lang_instruction = "\n\n**IMPORTANT**: Please generate the entire response in **CHINESE (Simplified)** as requested by the user.\n**重要**: 请根据用户要求，用**简体中文**生成所有回答。"
    else:
        target_lang_instruction = "\n\n**IMPORTANT**: Please generate the entire response in **ENGLISH**."

    final_prompt = f"""
{prompt_template}

{target_lang_instruction}

---

## Project Context / 项目上下文

The following is the analysis of the project you need to interview for:
以下是你需要进行面试的项目分析：

{summary_md}
"""

    # 4. Output
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(final_prompt)
        print(f"Prompt generated and saved to {args.output}")
        print("You can now copy the content of this file and paste it into your AI chat.")
    else:
        print("\n" + "="*80 + "\n")
        print(final_prompt)
        print("\n" + "="*80 + "\n")
        print("Copy the content above and paste it into your AI chat to generate interview questions.")

if __name__ == "__main__":
    main()
