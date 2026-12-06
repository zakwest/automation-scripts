import shutil, datetime
src = "data"
dst = f"backup_{datetime.date.today()}"
shutil.copytree(src, dst)
print("Backup done:", dst)
