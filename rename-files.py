import os
folder = "."
for i, f in enumerate(os.listdir(folder)):
    if f.endswith(".txt"):
        os.rename(f, f"file_{i}.txt")
