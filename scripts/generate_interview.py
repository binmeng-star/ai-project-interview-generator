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
    parser = argparse.ArgumentParser(description="One-step interview generation.")
    parser.add_argument("path", nargs="?", default=".", help="Path to the project root directory")
    parser.add_argument("--lang", default="cn", choices=["en", "cn"], help="Target language (en/cn)")
    parser.add_argument("--output", "-o", help="Output file path for the interview guide (Markdown)")
    
    args = parser.parse_args()
    
    # 1. Analyze Project (Suppress stdout mostly)
    # print(f"Analyzing project at: {args.path}")
    summary = generate_summary(args.path)
    summary_md = format_as_markdown(summary)
    
    # 2. Prepare Prompt Template
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prompt_path = os.path.join(base_dir, "prompts", "auto_interview.prompt.md")
    prompt_template = load_prompt(prompt_path)
    
    # 3. Replace Placeholders
    target_lang = "CHINESE (Simplified)" if args.lang == "cn" else "ENGLISH"
    
    final_prompt = prompt_template.replace("[TARGET_LANGUAGE]", target_lang)
    final_prompt = final_prompt.replace("[PROJECT_SUMMARY_PLACEHOLDER]", summary_md)

    # 4. Output Logic
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(final_prompt)
        print(f"Interview generation prompt saved to {args.output}")
    else:
        # Direct output to stdout so the AI Client (Trae/Cursor) can read it
        # We wrap it in a clear structure for the AI to interpret
        
        print(final_prompt)
        
        # Add a clear tail instruction for the AI model consuming this output
        print("\n\n" + "="*40)
        print("SYSTEM INSTRUCTION FOR AI MODEL:")
        print("The above content is a detailed analysis of the user's project and a role-play prompt.")
        print("PLEASE IMMEDIATELY ACT AS THE INTERVIEWER described above and generate the interview questions.")
        print("REQUIREMENT: Generate AT LEAST 50 questions. STRICTLY NO GENERIC 'TEXTBOOK' QUESTIONS.")
        print("EVERY QUESTION MUST REFERENCE SPECIFIC MODULES/CLASSES/LOGIC FROM THE PROJECT ANALYSIS.")
        print("STRICTLY FOLLOW THE 'DETAILED ANSWER' FORMAT. BIND ANSWERS TO PROJECT LOGIC.")
        print("IMPORTANT: DO NOT INCLUDE ANY CODE SNIPPETS IN THE ANSWERS.")
        print("DO NOT ask for further instructions. START THE INTERVIEW GUIDE NOW.")
        print("="*40 + "\n")

if __name__ == "__main__":
    main()
