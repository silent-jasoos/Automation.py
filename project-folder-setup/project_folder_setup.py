import os
os.makedirs(r"C:\Desktop\Project\logs", exist_ok=True)
os.makedirs(r"C:\Desktop\Project\src", exist_ok=True)
os.makedirs(r"C:\Desktop\Project\assets", exist_ok=True)

os.chdir(r"C:\Desktop\Project\assets")
folder_path= "README.txt"
with open( folder_path,"w") as f:
    f.write("This is my first file")



os.chdir(r"C:\Desktop\Project\logs")
folder_path= "README.txt"
with open( folder_path,"w") as f:
    f.write("This is my first file")

os.chdir(r"C:\Desktop\Project\src")
folder_path= "README.txt"
with open( folder_path,"w") as f:
    f.write("This is my first file")
