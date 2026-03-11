import os

IGNORED_DIRS = {
    '.git', '.idea', '.vscode', '.svn', '.hg',
    'node_modules', 'bower_components', 'dist', 'build', 'target',
    'venv', '.venv', '__pycache__', 'coverage',
    'tmp', 'temp', 'logs', '.DS_Store', 'vendor'
}

IGNORED_FILES = {
    '.DS_Store', 'Thumbs.db', 'desktop.ini',
    'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml',
    'cargo.lock', 'go.sum', 'composer.lock'
}

def scan_repository(root_path):
    """
    Recursively scans a repository, ignoring common directories and files.
    Returns a dictionary with directory structure and file list.
    """
    project_structure = {
        "directories": [],
        "files": [],
        "tree": {}
    }

    if not os.path.isdir(root_path):
        return {"error": f"Path '{root_path}' is not a directory."}

    for root, dirs, files in os.walk(root_path):
        # Modify dirs in-place to skip ignored directories
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
        
        rel_root = os.path.relpath(root, root_path)
        if rel_root == ".":
            rel_root = ""
        else:
            project_structure["directories"].append(rel_root)

        for file in files:
            if file in IGNORED_FILES:
                continue
                
            rel_path = os.path.join(rel_root, file) if rel_root else file
            project_structure["files"].append(rel_path)
            
            # Build a simple tree representation
            parts = rel_path.split(os.sep)
            current_level = project_structure["tree"]
            for part in parts[:-1]:
                if part not in current_level:
                    current_level[part] = {}
                current_level = current_level[part]
            current_level[parts[-1]] = None  # Leaf node

    return project_structure

if __name__ == "__main__":
    import json
    import sys
    
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    result = scan_repository(path)
    print(json.dumps(result, indent=2))
