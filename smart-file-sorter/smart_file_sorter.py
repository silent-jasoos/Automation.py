import os
import shutil

CATEGORIES = {
    "Music": [".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg", ".wma", ".opus"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".3gp"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".tiff", ".ico", ".heic"],
    "Documents": [".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".txt", ".csv", ".odt", ".rtf", ".md"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
    "Code": [".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".json", ".sql"],
    "Programs": [".exe", ".msi", ".apk"],
}

names = list(CATEGORIES)
for number, name in enumerate(names, start=1):
    print(f"{number}. {name}")
print(f"{len(names) + 1}. All of the above")

answer = input("Choose one or more numbers, e.g. 1,3,6: ")
choices = [part.strip() for part in answer.split(",") if part.strip()]
options = [str(n) for n in range(1, len(names) + 2)]
if not choices or any(c not in options for c in choices):
    raise SystemExit("Invalid choice. Nothing was moved.")

if options[-1] in choices:
    selected = names
else:
    selected = [names[int(c) - 1] for c in dict.fromkeys(choices)]
script = os.path.abspath(__file__)
moved = 0

for filename in os.listdir("."):
    if not os.path.isfile(filename) or os.path.abspath(filename) == script:
        continue
    ext = os.path.splitext(filename)[1].lower()
    for folder in selected:
        if ext in CATEGORIES[folder]:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, filename)
            if os.path.exists(target):
                print(f"Skipped {filename}: already in {folder}")
            else:
                shutil.move(filename, target)
                moved += 1

print(f"Moved {moved} file(s).")
