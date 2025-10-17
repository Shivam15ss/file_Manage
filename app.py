import os
def create_file(filename):
    try:
        with open(filename, 'x')as f:
            print(f"File Name {filename}: Created successfully!")
    except FileExistsError:
        print(F'File name {filename} already exists!')

    except Exception as E:
        print("An error occurred!")

def view_all_files():
    files = os.listdir()
    if not files:
        print('No file found!')
    else:
        print('Files in directory!')
        for file in files:
            print(file + "\n")

def delete_file(filename):
    try:
        os.remove(filename)
        print(f'{filename} has been deleted successfully!')
    except FileNotFoundError:
        print("file not found")

    except Exception as e:
        print("An error occurred!")

def read_file(filename):
    try:
        with open('sample.txt', 'r') as f:
            content = f.read()
            print(f"content of '{filename}' : \n {content}")

    except FileNotFoundError:
        print(f"{filename} file not found!")

    except Exception as e:
        print("An error occurred!")

def edit_file(filename):
    try:
        with open('sample.txt', 'a') as f:
            content = input('enter data to add =') 
            f.write(content + "\n")
            print(f"content added to {filename} Successfull")

    except FileNotFoundError:
        print(f"{filename} file not found!")

    except Exception as e:
        print("An error occurred!")

def main():
    while True:
        print('FILE MANAGEMENT APP')
        print('1:Create file')
        print('2:View all file')
        print('3:Delete file')
        print('4:Read file')
        print('5:Edit file')
        print('6:Exit')

        choice = input('Enter the your choice(1-6):')

        if choice == '1':
            filename = input("Enter the file_name to create =")
            create_file(filename)
        
        elif choice == '2':
            view_all_files()

        elif choice == '3':
            filename = input("Enter the file_name to delete_file =")
            delete_file(filename)
            
        elif choice == '4':
            filename = input("Enter the file_name to read_file =")
            read_file(filename)
            
        elif choice == '5':
            filename = input("Enter the file_name to edit_file =")
            edit_file(filename)
        
        elif choice == '6':
            print('closing the app.......')
            break

        else:
            print('Invalide systax')
        
main()
        



