import sys


def main():
    check_condition = True
    while check_condition:
        sys.stdout.write("$ ")
        valid_commands = ["echo", "cd", "clear", "ls", "exit", "help"]

        command = input()
        if command is not None and command not in valid_commands:
            print(f"{command}: command not found")
        elif command == "exit":
            break



if __name__ == "__main__":
    main()
