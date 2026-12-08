import os
os.makedirs(r"C:\Desktop\School\Linear Algebra",exist_ok=True)
os.makedirs(r"C:\Desktop\School\Oops",exist_ok=True)
os.makedirs(r"C:\Desktop\School\Fahm-e-Quran",exist_ok=True)

os.chdir(r"C:\Desktop\School\Fahm-e-Quran")
folder="notes.txt"
with open("notes.txt","w") as f:
    f.write("Enpty Folder")
    
    os.chdir(r"C:\Desktop\School\Oops")
folder="notes.txt"
with open("notes.txt","w") as f:
    f.write("Enpty Folder")
    
    os.chdir(r"C:\Desktop\School\Linear Algebra")
folder="notes.txt"
with open("notes.txt","w") as f:
    f.write("Enpty Folder");
    