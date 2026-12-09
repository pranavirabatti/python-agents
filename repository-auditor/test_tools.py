
from project_tools import (
    list_project_files,
    read_file,
    get_project_structure,
    get_dependencies
)

PROJECT_PATH = r"C:\Users\Admin\Desktop\Agents\python-agents"

print("\n--- PROJECT FILES ---")

files = list_project_files(PROJECT_PATH)

for file in files:
    print(file)


print("\n--- PROJECT STRUCTURE ---")

print(get_project_structure(PROJECT_PATH))


print("\n--- REQUIREMENTS ---")

print(get_dependencies(PROJECT_PATH))


print("\n--- READING README ---")

try:
    content = read_file(PROJECT_PATH, "README.md")
    print(content[:1000])

except Exception as error:
    print(error)
