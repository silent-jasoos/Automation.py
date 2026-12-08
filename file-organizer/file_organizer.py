
import os
import shutil

# os.chdir(r"C:\Users\adire\Downloads")
files = os.listdir(".")

for filename in files:
    split = filename.split(".")

    if len(split) < 2:
        continue

    name = split[0]
    ext = split[-1]

    if ext == "docx":
        os.makedirs("Word_docx", exist_ok=True)
        shutil.move(filename, r"Word_docx\\" + filename)  # ✅ Windows path
    if ext == "pdf":
        os.makedirs("Pdf_files", exist_ok=True)
        shutil.move(filename, r"pdf_files\\" + filename)  # ✅ Windows path
    if ext == "html":
        os.makedirs("HTML_files", exist_ok=True)
        shutil.move(filename, r"HTML_files\\" + filename)  # ✅ Windows path
    if ext == "png" or ext=="jpeg":
        os.makedirs("Images(png and jpeg)", exist_ok=True)
        shutil.move(filename, r"Images(png and jpeg)\\" + filename)  # ✅ Windows path    
    if ext == "gif":
        os.makedirs("GIF", exist_ok=True)
        shutil.move(filename, r"GIF\\" + filename)  # ✅ Windows path    
    if ext == "exe":
        os.makedirs("Exe files", exist_ok=True)
        shutil.move(filename, r"Exe files\\" + filename)  # ✅ Windows path    
    if ext == "pptx":
        os.makedirs("pptx", exist_ok=True)
        shutil.move(filename, r"pptx\\" + filename)  # ✅ Windows path    
    if ext == "jpg":
        os.makedirs("Image(jpg)", exist_ok=True)
        shutil.move(filename, r"Image(jpg)\\" + filename)  # ✅ Windows path  