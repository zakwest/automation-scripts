import os, shutil
CATEGORIES = {
    "Images": [".jpg", ".png", ".gif"],
    "Docs": [".pdf", ".docx", ".txt"],
    "Archives": [".zip", ".tar", ".gz"],
}
def organize(folder):
    for f in os.listdir(folder):
        for cat, exts in CATEGORIES.items():
            if any(f.lower().endswith(e) for e in exts):
                os.makedirs(os.path.join(folder, cat), exist_ok=True)
                shutil.move(os.path.join(folder, f), os.path.join(folder, cat, f))
                break
