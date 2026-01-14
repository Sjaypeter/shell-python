import sys
import shutil


def main():

    while 1:
        sys.stdout.write("$ ")
        command = input()
        parts = command.split()
        if command == "exit":
            break
        elif parts[0] == "echo":
            print(" ".join(parts[1:]))

        elif parts[0] == "type":
            if parts[1] == "echo" or parts[1] == "exit" or parts[1] == "type":
                print(f"{parts[1]} is a shell builtin")
            elif (path := shutil.which(parts[1])) is not None:
                print(f"{parts[1]} is {path}")
            else:
                print(f"{" ".join(parts[1: ])}: not found")

        else:
            print(f"{command}: command not found")
        

if __name__ == "__main__":
    main()
