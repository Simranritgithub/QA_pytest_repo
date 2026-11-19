from pathlib import Path
import sys
script_dir = Path(__file__).resolve().parent #'C:\Users\Simran Rout\Downloads\pythonBasics\pythonBasics'
project_root = script_dir.parent #'C:\Users\Simran Rout\Downloads\pythonBasics'
sys.path.insert(0, str(project_root)) # Put parent directory in sys.path to import modules from it
file = open(script_dir / "ChildImp.py")
# content = file.read()
# exec(content)
content=''
for _ in range(13):
    content += file.readline()
exec(content)

file.close()
