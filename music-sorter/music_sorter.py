#!\usr\bin\env python
import os 
import shutil

files=os.listdir(".")

for filename in files:
    split=filename.split(".")#it willl split from where dot arrive 
    # print(split)
    if len(split) <2 :
        print(f"Skipping")#two characters cannnpt have filename and extension both
        continue
    name=split[0]
    ext=split[1]
    # print (name)
    # print (ext)

    if ext=="mp3":
        os.makedirs("Music",exist_ok=True)
        shutil.move(filename ,r"Music/" +filename)# take file in filename and put in music directory and +filename means name be remain same as before 
