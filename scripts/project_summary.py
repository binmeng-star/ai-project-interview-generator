import json
import argparse
import os
import sys

# Ensure current directory is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scan_repository import scan_repository
from detect_language import detect_language
from extract_modules import extract_modules

def generate_summary(root_path):
    """
    Orchestrates the project analysis by combining scan, language detection, and module extraction.
    Enhanced to provide more detailed architectural context.
    """
    
    # 1. Scan Repository
    # print(f"Scanning repository: {root_path}...")
    scan_result = scan_repository(root_path)
    if "error" in scan_result:
        return scan_result
    
    files = scan_result.get("files", [])
    
    # 2. Detect Language
    # print("Detecting languages...")
    lang_result = detect_language(files)
    
    # 3. Extract Modules
    # print("Extracting modules...")
    module_result = extract_modules(files)
    
    # 4. Identify Key Configuration Files
    key_files = {}
    important_configs = [
        "package.json", "pom.xml", "go.mod", "Cargo.toml", 
        "requirements.txt", "Dockerfile", "docker-compose.yml",
        "README.md", "skill.yaml", "Makefile", "settings.py", "application.yml"
    ]
    
    for file in files:
        filename = os.path.basename(file)
        if filename in important_configs:
            try:
                file_path = os.path.join(root_path, file)
                if os.path.exists(file_path):
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        # Intelligent truncation: Keep first 1000 and last 500 chars if too long
                        if len(content) > 2000:
                            content = content[:1500] + "\n... (truncated) ...\n" + content[-500:]
                        key_files[file] = content
            except Exception as e:
                key_files[file] = f"Error reading file: {str(e)}"

    # 5. Compile Final Summary
    summary = {
        "project_name": os.path.basename(os.path.abspath(root_path)),
        "stats": {
            "total_files": len(files),
            "directories": len(scan_result.get("directories", []))
        },
        "technology": lang_result,
        "architecture": {
            "modules": module_result,
            "structure_tree": scan_result.get("tree", {})
        },
        "key_files_content": key_files
    }
    
    return summary

def format_as_markdown(summary):
    """
    Formats the summary into a clean Markdown format for LLM consumption.
    Enhanced for better readability and context extraction.
    """
    md = f"# Project Analysis Report: {summary['project_name']}\n\n"
    
    md += "## 1. Project Statistics\n"
    md += f"- **Total Files**: {summary['stats']['total_files']}\n"
    md += f"- **Primary Language**: {summary['technology']['primary_language']}\n\n"
    
    md += "## 2. Technology Stack\n"
    md += f"- **Languages**: {', '.join([l['language'] for l in summary['technology']['languages']])}\n"
    md += f"- **Frameworks/Tools**: {', '.join(summary['technology']['frameworks'])}\n\n"
    
    md += "## 3. Architectural Modules Structure\n"
    for module, data in summary['architecture']['modules'].items():
        if module != "other" and data['count'] > 0:
            md += f"### {module.capitalize()} Module\n"
            md += f"- **File Count**: {data['count']}\n"
            md += "- **Representative Files**:\n"
            for f in data['example_files'][:5]:
                md += f"  - `{f}`\n"
            md += "\n"
    
    md += "## 4. Key Configuration Context\n"
    for file, content in summary['key_files_content'].items():
        md += f"### File: `{file}`\n"
        md += "```"
        # Determine language for code block
        ext = os.path.splitext(file)[1][1:]
        if ext in ['json', 'xml', 'yaml', 'yml', 'toml', 'py', 'js', 'md']:
            md += ext
        md += "\n" + content + "\n```\n\n"
        
    return md

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a comprehensive project summary.")
    parser.add_argument("path", nargs="?", default=".", help="Path to the project root directory")
    parser.add_argument("--output", "-o", help="Output file path (JSON or MD)")
    parser.add_argument("--format", "-f", choices=['json', 'md'], default='json', help="Output format")
    
    args = parser.parse_args()
    
    summary = generate_summary(args.path)
    
    output_content = ""
    if args.format == 'md':
        output_content = format_as_markdown(summary)
    else:
        output_content = json.dumps(summary, indent=2)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output_content)
        print(f"Summary saved to {args.output}")
    else:
        print(output_content)
