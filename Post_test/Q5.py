file = input("Enter file name")
try:
    with open(file,"r" ) as files:
        lines=files.readlines()
        if not lines:
            print("file is empty")
        else:
            print(f"Total number of lines in the file; {len(lines)}")  
except FileNotFoundError:
    print("file doesn't exist")  
finally:
    print("Operation completed")    