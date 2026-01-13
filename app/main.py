import sys


def main():
    check_condition = True
    while check_condition:
        sys.stdout.write("$ ")

        command = input()
        print(f"{command}: command not found")



if __name__ == "__main__":
    main()
