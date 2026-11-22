from pathlib import Path
import sys
script_dir = Path(__file__).resolve().parent #'C:\Users\Simran Rout\Downloads\pythonBasics\pythonBasics'
project_root = script_dir.parent #'C:\Users\Simran Rout\Downloads\pythonBasics'
sys.path.insert(0, str(project_root)) # Put parent directory in sys.path to import modules from it
file = open(script_dir / "ChildImp.py")
# content = file.read()
# exec(content)
# content=''
# for _ in range(13):
#     content += file.readline()
# exec(content)

#Print exactly what is in the file using readlines() method
for _ in file.readlines():
    print (_)
#Print exactly in the convert type of readlines()method
# my_list=file.readlines()
# print(my_list)
# file.close()

