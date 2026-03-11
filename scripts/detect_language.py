import os

# Mapping file extensions to languages
LANGUAGE_EXTENSIONS = {
    '.java': 'Java',
    '.py': 'Python',
    '.js': 'JavaScript',
    '.ts': 'TypeScript',
    '.jsx': 'React (JS)',
    '.tsx': 'React (TS)',
    '.go': 'Go',
    '.rs': 'Rust',
    '.cpp': 'C++',
    '.c': 'C',
    '.h': 'C/C++',
    '.hpp': 'C++',
    '.php': 'PHP',
    '.rb': 'Ruby',
    '.cs': 'C#',
    '.swift': 'Swift',
    '.kt': 'Kotlin',
    '.scala': 'Scala',
    '.lua': 'Lua',
    '.pl': 'Perl',
    '.sh': 'Shell',
    '.ps1': 'PowerShell',
    '.sql': 'SQL',
    '.html': 'HTML',
    '.css': 'CSS',
    '.scss': 'Sass',
    '.less': 'Less',
    '.json': 'JSON',
    '.xml': 'XML',
    '.yaml': 'YAML',
    '.yml': 'YAML',
    '.md': 'Markdown',
    '.toml': 'TOML'
}

# Key files indicating frameworks or languages
KEY_FILES = {
    'package.json': 'Node.js / JavaScript / TypeScript',
    'pom.xml': 'Java (Maven)',
    'build.gradle': 'Java/Kotlin (Gradle)',
    'go.mod': 'Go',
    'Cargo.toml': 'Rust',
    'requirements.txt': 'Python',
    'Pipfile': 'Python',
    'setup.py': 'Python',
    'pyproject.toml': 'Python',
    'composer.json': 'PHP',
    'Gemfile': 'Ruby',
    'mix.exs': 'Elixir',
    'Dockerfile': 'Docker',
    'docker-compose.yml': 'Docker Compose',
    'Makefile': 'Make',
    'tsconfig.json': 'TypeScript',
    'angular.json': 'Angular',
    'vue.config.js': 'Vue.js',
    'nuxt.config.js': 'Nuxt.js',
    'next.config.js': 'Next.js'
}

def detect_language(files):
    """
    Detects the primary language(s) and potential frameworks based on file extensions and key files.
    """
    detected_languages = {}
    detected_frameworks = set()
    file_count = 0
    
    for file_path in files:
        file_name = os.path.basename(file_path)
        ext = os.path.splitext(file_name)[1].lower()
        
        # Check extensions
        if ext in LANGUAGE_EXTENSIONS:
            lang = LANGUAGE_EXTENSIONS[ext]
            detected_languages[lang] = detected_languages.get(lang, 0) + 1
            file_count += 1
            
        # Check key files
        if file_name in KEY_FILES:
            detected_frameworks.add(KEY_FILES[file_name])

    # Calculate percentage
    sorted_languages = sorted(detected_languages.items(), key=lambda item: item[1], reverse=True)
    total_detected = sum(detected_languages.values())
    
    language_breakdown = []
    if total_detected > 0:
        for lang, count in sorted_languages:
            percentage = (count / total_detected) * 100
            language_breakdown.append({
                "language": lang,
                "count": count,
                "percentage": round(percentage, 2)
            })
    
    primary_language = language_breakdown[0]["language"] if language_breakdown else "Unknown"

    return {
        "primary_language": primary_language,
        "languages": language_breakdown,
        "frameworks": list(detected_frameworks),
        "total_files_analyzed": file_count
    }

if __name__ == "__main__":
    import json
    import sys
    
    # Assume files are passed via stdin or scan current dir
    if len(sys.argv) > 1:
        # If passed as arg, assume it's a directory to scan
        from scan_repository import scan_repository
        scan_result = scan_repository(sys.argv[1])
        files = scan_result.get("files", [])
    else:
        # Default scan current dir
        from scan_repository import scan_repository
        scan_result = scan_repository(".")
        files = scan_result.get("files", [])

    result = detect_language(files)
    print(json.dumps(result, indent=2))
