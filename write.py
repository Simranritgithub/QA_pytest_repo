from pathlib import Path
import sys
script_dir = Path(__file__).resolve().parent #'c:\Users\Simran Rout\Downloads\QA_imp\Python_course'
project_root = script_dir
 #'c:\Users\Simran Rout\Downloads\QA_imp\Python_course'
sys.path.insert(0, str(project_root)) # Put parent directory in sys.path to import modules from it
with open(script_dir / "file_data.txt","r+") as file:
     data=file.readlines()
     print(f'data in list {data}')
     reverse=(data[::-1])
     print(f'data in reverse {reverse}')

     comment=file.writelines("\n # new data added\n")
     new_data=file.writelines("\n".join(reverse))
     #Counting the number of lines in the file using readline() method
with open(script_dir / "file_data.txt","r") as file:
     count=0
     content=file.readline()
     while content != '':
        count+=1
        content=file.readline()
     print(f'Total number of lines: {count}')
    



