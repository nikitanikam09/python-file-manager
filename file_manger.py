from pathlib import Path
import os


def create_folder():
   try:
       name = input("please tell your folder name:-")
       p = Path(name)
       p.mkdir()
       print("folder create successfully")
   except Exception as err:
       print("sorry an error occured as {err}")

def read_file_folder():
    p = Path("")
    items = list(p.rglob("*"))
    for i, v in enumerate(items):
        print(f"{i + 1} : {v}")


def update_folder():
    try:  

       read_file_folder()
       old_name = input(" please tell which folder you want to update:-")
       p = Path(old_name)
       if p.exists() and p.is_dir():
           new_name = ("please tell your new folder name:-")
           new_p = Path (new_name)
           p.rename(new_p)
           print("your folder name updated successfully")
       else:
          print("no such folder exist")

    except Exception as err:
      print("An error occured as {err}")
def delete_folder():
    try:
        read_file_folder()
        name = input("please tell which folder you want to delete:- ")
        p = Path(name)
        if p.exists() and p.is_dir():
            p.rndir()
            print("folder deleted sucessfully")
        else:
            print("no such folder exist")
    except Exception as err:
        print("there was an error as {err}")

def create_file():
    try:
        read_file_folder()
        name = input("please tell your file name:- ")
        p = Path(name)
        if not p.exist():
            with open(name,"w") as fs:
                data = input("write what you want in this file:-")
                fs.write(data)
                print("file created successfully")
        else:
            print("sorry this name file already exist:-")
    except Exception as err:
        print("An error occured {err}")

def read_file():
    try:
        read_file_folder()
        name = input("please tell your file name:-")
        p = Path(name)
        if not p.exist() and p.is_file():
            with open(name,'r') as fs:
                content = fs.read()
                print("your file content is :-")
                print(content)
        else:
            print("sorry no such file exist")
    except Exception as err:
        print("An error occured {err}")

def update_file():
    try:
        read_file_folder()
        name = input("please tell your file name:-")
        p = Path(name)
        if p.exists() and p.is_file():
            print("options")
            print("1. for renaming the file")
            print("2. for appending something in the file")
            print("3. for overwriting the file content")
            choice = int(input("tell your choice : "))

            if choice == 1:
                new_name = input("tell your new name with extension:-")
                new_p = Path(new_name)
                if not new_p.exist():
                    p.rename(new_p)
                    print("your file name is changed sucessfully")
                else:
                    print("sorry this name already exists")

            if choice == 2:
                with open(name,'a') as fs:
                    data = input("what you want to append :")
                    fs.write(""+ data)
                    print("data appended sucessfully")

            if choice == 3:
                with open(name,'w') as fs:
                    data = input("what you want to overwrite")
                    fs.write(data)
                    print("data changed sucessfully")
    except Exception as err:
        print("An error occurd as {err}")

def delete_file():
    try:
        read_file_folder()
        name = input("tell your file name with extensions:-")
        p = Path(name)
        if p.exist() and p.is_file():
            p.unlink()
            print("file deleted sucessfully")
        else:
            print("no such file exist")

    except Exception as err:
        print("An error occured as {err}")





        
while True:
    print("options :-")

    print("1.create a folder")
    print("2.read files and folders")
    print("3.update the folder")
    print("4.delete the folder")
    print("5.create a file")
    print("6.read a file")
    print("7.update a file")
    print("8.delete a file")
print("0.exit the programme")

choice = int(input("please choose your options"))

if choice == 1:
    create_folder()

if choice == 2:
    read_file_folder()

if choice == 3:
    update_folder()

if choice == 4:
    delete_folder()

if choice == 5:
    create_file()

if choice == 6:
    read_file()

if choice == 7:
    update_file()

if choice == 8:
    delete_file()

