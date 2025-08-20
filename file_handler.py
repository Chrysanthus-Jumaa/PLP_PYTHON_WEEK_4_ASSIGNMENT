# The program below works to receive the name of a text file in question. It checks if the
# text file is present, reads it and creates a modified version to showcase that the file 
# has been read successfully. If not, the program shall handle the errors for an absent file
# along with the inability to read a file
print("Hello. This program works to read text files")
filename = str(input("Enter the name of your text file: "))
# creating function to handle reading and writing
def file_handler(filename):
    try:
        with open(f"{filename}.txt","r") as firstfile, open(f"second.txt","w") as secondfile:
            secondfile.write("This is the second file.\n")
            for line in firstfile:
                secondfile.write(line)
            secondfile.write("\nThis file is modified!")

        #reopening the second file in read mode so that I can print it out onto the console
        with open(f"second.txt","r") as finalfile:
            finalfile = finalfile.read()
            print(finalfile)
            
    except FileNotFoundError:
        return f"File not found."
    
    except PermissionError:
        return f"You are not permitted to view this file."
    
    except IsADirectoryError:
        return f"This is a directory. Not a file"
    except TypeError:
        return f"Please type in alphabetical characters unless your file is a combination of letters and numbers"
    
print(file_handler(filename))
