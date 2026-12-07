# Run from inside this folder:  cd 11-files-modules  then  python example.py
from greetings import hello

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Loops repeat code.\n")
    f.write("Functions return values.\n")

with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("Files outlive programs.\n")

with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

print(hello("Ada"))
