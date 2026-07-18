import os
import sys
import yaml

def check_skill_file(filepath):
    print(f"Checking {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if not content.startswith('---\n') and not content.startswith('---\r\n'):
        print(f"Error: {filepath} does not start with YAML frontmatter (---)")
        return False
    
    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f"Error: {filepath} is missing closing frontmatter delimiter (---)")
        return False
    
    frontmatter_str = parts[1]
    try:
        data = yaml.safe_load(frontmatter_str)
        if not isinstance(data, dict):
            print(f"Error: Frontmatter in {filepath} is not a valid YAML dictionary")
            return False
        
        required_keys = ['name', 'description']
        for key in required_keys:
            if key not in data:
                print(f"Error: Missing required frontmatter key '{key}' in {filepath}")
                return False
                
        # Validate values
        if not data['name']:
            print(f"Error: Key 'name' is empty in {filepath}")
            return False
        if not data['description']:
            print(f"Error: Key 'description' is empty in {filepath}")
            return False
            
    except yaml.YAMLError as exc:
        print(f"Error parsing YAML in {filepath}: {exc}")
        return False
        
    return True

def main():
    errors = 0
    # The workspace root is two directories up from this script (.github/scripts/lint_skills.py)
    workspace = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    
    for root, dirs, files in os.walk(workspace):
        # Exclude directories
        dirs[:] = [d for d in dirs if d not in ['.git', '.github', 'venv', '.venv', 'node_modules']]
        
        for file in files:
            if file == 'SKILL.md':
                filepath = os.path.join(root, file)
                if not check_skill_file(filepath):
                    errors += 1
                    
    if errors > 0:
        print(f"\nFailed: {errors} SKILL.md files had linting errors.")
        sys.exit(1)
    else:
        print("\nAll SKILL.md files passed verification successfully!")
        sys.exit(0)

if __name__ == '__main__':
    main()
