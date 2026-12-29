import os
import shutil
import stat
import git

ALLOWED_EXTENSIONS = {'.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.cpp', '.c', '.go', '.html', '.css', '.md', '.json'}
IGNORED_DIRS = {'.git', 'node_modules', 'venv', '.venv', '__pycache__', 'dist', 'build'}

def remove_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def fetch_repo_code(repo_url: str, max_chars: int = 25000) -> str:
    temp_dir = "./temp_repo"
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir, onerror=remove_readonly)

    print(f"Cloning {repo_url}...")
    git.Repo.clone_from(repo_url, temp_dir, depth=1)

    extracted_code = []
    total_chars = 0

    for root, dirs, files in os.walk(temp_dir):
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
        for file in files:
            if any(file.endswith(ext) for ext in ALLOWED_EXTENSIONS):
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, temp_dir)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        chunk = f"\n--- FILE: {rel_path} ---\n{content}\n"
                        if total_chars + len(chunk) > max_chars:
                            break
                        extracted_code.append(chunk)
                        total_chars += len(chunk)
                except Exception:
                    continue

    shutil.rmtree(temp_dir, onerror=remove_readonly)
    return "".join(extracted_code)

if __name__ == "__main__":
    test_url = "https://github" + ".com/octocat/Hello-World"
    code = fetch_repo_code(test_url)
    print(f"Successfully extracted {len(code)} characters!")
    print(code[:500])
