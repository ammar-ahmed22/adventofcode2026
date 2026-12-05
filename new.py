import toml
import sys
from helpers import Directory, File

# Creates a new day directory and populates the files
def add_script_to_pyproject(day: str):
    with open("pyproject.toml", "r") as file:
        config = toml.load(file)

    if day in config["project"]["scripts"]:
        print(f"{day} already exists!")
        return False

    config["project"]["scripts"][day] = f"{day}.{day}:main"
    # print(config["project"])
    with open("pyproject.toml", "w") as file:
        toml.dump(config, file)
        print(f"Updated pyproject.toml with {day} script")
    return True

def create_directory(day: str):
    dir = Directory(day)
    dir.create()
    print(f"Created {day} directory")

def create_files(day: str):
    base = f"./{day}"
    File(f"{base}/{day}.py").create()
    print(f"Created {day}.py file")
    File(f"{base}/__init__.py").create()
    print(f"Created {day} __init__.py file")
    File(f"{base}/problem.txt").create()
    print(f"Created {day} problem.txt file")
    File(f"{base}/test_{day}.py").create()
    print(f"Created {day} test file")

def populate_main_file(day: str):
    file = File(f"./{day}/{day}.py")
    base_content = f"""
def main():
    print("hello from {day}")

if __name__ == "__main__":
    main()
    """
    file.overwrite(base_content)
    print(f"Populated {day}.py file")




def main():
    args = sys.argv[1:]
    if len(args) != 1:
        print("uv run new requires one argument of the day to add")
        return
    day = args[0]

    if not add_script_to_pyproject(day):
        return

    create_directory(day)
    create_files(day)
    populate_main_file(day)


