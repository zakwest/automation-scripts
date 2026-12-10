import os, time, glob
for f in glob.glob("/tmp/*.tmp"):
    if time.time() - os.path.getmtime(f) > 86400:
        os.remove(f)
        print("Removed", f)
