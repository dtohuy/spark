import os

BASE_DIR = "/Users/kiya/Documents/Workstation/open-source/spark"
TARGET_BASE = os.path.join(BASE_DIR, "memo", "sql-source-readmes")

directories_to_scan = [
    "sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst",
    "sql/core/src/main/scala/org/apache/spark/sql/execution",
    "sql/hive/src/main/scala/org/apache/spark/sql/hive",
    "sql/connect"
]

import shutil

def is_meaningful_dir(path):
    # check if path is a directory
    if not os.path.isdir(path):
        return False
    # skip some target/build dirs if they exist, though typically not here
    return True

for relative_path in directories_to_scan:
    full_path = os.path.join(BASE_DIR, relative_path)
    if not os.path.exists(full_path):
        continue

    # List subdirectories
    subdirs = [d for d in os.listdir(full_path) if os.path.isdir(os.path.join(full_path, d))]
    
    for subdir in subdirs:
        target_dir = os.path.join(TARGET_BASE, relative_path, subdir)
        os.makedirs(target_dir, exist_ok=True)
        
        readme_path = os.path.join(target_dir, "README.md")
        if not os.path.exists(readme_path):
            print(f"Missing README.md in {target_dir}, creating it...")
            with open(readme_path, "w", encoding="utf-8") as f:
                f.write(f"# {subdir.capitalize()} 模块\n\n")
                f.write(f"## 模块描述\n")
                f.write(f"此目录包含与 `{subdir}` 相关的 Spark SQL 源码实现。\n\n")
                
                f.write(f"## 关键类与文件\n")
                f.write("此目录下包含以下重要源码文件与子模块（部分核心内容）：\n\n")
                
                actual_files = [f for f in os.listdir(os.path.join(full_path, subdir)) if os.path.isfile(os.path.join(full_path, subdir, f))]
                
                for file in actual_files[:10]:
                    f.write(f"- `{file}`\n")
                
                f.write("\n")
                f.write(f"---\n*这是对 `{os.path.join(relative_path, subdir)}` 的源码功能结构总结。*\n")

