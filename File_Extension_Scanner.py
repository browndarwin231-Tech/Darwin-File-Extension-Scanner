filename = input("Enter file name: ")

if filename.endswith(".exe"):
    print("High Risk File")
elif filename.endswith(".bat"):
    print("High Risk File")
elif filename.endswith(".scr"):
    print("High Risk File")
elif filename.endswith(".zip"):
    print("Compressed File")
else:
    print("File Appears Safe")

print("Created by Darwin Brown")
