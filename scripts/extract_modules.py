import re
import os

# Common architectural module patterns
MODULE_PATTERNS = {
    "controller": [r"controllers?/", r"api/", r"routes?/", r"handlers?/"],
    "service": [r"services?/", r"business/", r"usecases?/"],
    "repository": [r"repositories?/", r"dao/", r"data/", r"db/", r"models?/"],
    "domain": [r"domain/", r"entities?/"],
    "infrastructure": [r"infra/", r"config/", r"drivers?/"],
    "frontend": [r"src/components/", r"src/pages/", r"src/views/", r"public/"],
    "test": [r"tests?/", r"spec/"],
    "util": [r"utils?/", r"helpers?/", r"common/", r"shared/"]
}

def extract_modules(files):
    """
    Categorizes files into architectural modules based on path patterns.
    """
    modules = {key: [] for key in MODULE_PATTERNS}
    modules["other"] = []

    for file_path in files:
        matched = False
        normalized_path = file_path.replace("\\", "/") # Ensure consistent separators

        for module_type, patterns in MODULE_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, normalized_path, re.IGNORECASE):
                    modules[module_type].append(file_path)
                    matched = True
                    break
            if matched:
                break
        
        if not matched:
            modules["other"].append(file_path)

    # Summarize module counts
    summary = {}
    for module, file_list in modules.items():
        if file_list:
            summary[module] = {
                "count": len(file_list),
                "example_files": file_list[:5] # Show first 5 examples
            }

    return summary

if __name__ == "__main__":
    import json
    import sys
    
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

    result = extract_modules(files)
    print(json.dumps(result, indent=2))
