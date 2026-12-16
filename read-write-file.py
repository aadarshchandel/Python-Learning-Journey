#writing to a file 
with open("notes.txt","w") as f:
     f.write("Line 1: Learning Python\n")
     f.write("Line 2: file handling is easy\n")
     f.writelines(["Line 3: with statement\n","Line 4: closes automatically\n"])
#Reading the whole file
with open("notes.txt","r") as f:
     content=f.read()
     print(content)
#Reading line by line (memory efficient for big files)
with open("notes.txt","r") as f:
     for line in f:
          print(line.strip())
#Reading into a list of lines
with open("notes.txt","r") as f:
     lines=f.readlines()
     print(lines)
with open("notes.txt","a") as f:
     f.write("Line 5: append later\n")
with open("notes.txt","r") as f:
     content=f.read()
     print(content)
#SAfely handling a missing file
try:
     with open("missing.txt","r") as f:
          print(f.read())
except FileNotFoundError:
     print("File not found!")

with open("note.txt","w") as f:
    f.write("Line 1 This is the Holly Place\n")
    f.write("Line 2 This is the Holly Place Ujjain\n")
    f.writelines(["Line 3 This is the City of Temples\n" "Line 4 This is the Place famous for  of Mahakal\n"])
with open("note.txt","r") as f:
        content= f.read()
        print(content)
with open("note.txt","r") as f:
      for line in f:
            print(line.strip())
with open("note.txt","r") as f:
      lines=f.readlines()
      print(lines)
with open("note.txt","a") as f:
      f.write("append Line 5 using append function\n")

try:
      with open("not.txt" "r") as f:
            print(f.read())
except FileNotFoundError:
      print("File Not Found")