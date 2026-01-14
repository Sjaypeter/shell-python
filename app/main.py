import sys


BUILTINS = {

    "type": lambda x: print(f"{x} is a shell in builtin" if x in BUILTINS else f"{x}: not found"),
    "exit": lambda code = 0, *_: sys.exit(int(code)),
    "echo": lambda *args : print(" ".join(args)),
}

def main():
    check_condition = True
    while check_condition:
        sys.stdout.write("$ ")
        sys.stdout.flush()

        usr_input = input().split()
        cmd = usr_input[0]
        args = usr_input[1:]

        if cmd in BUILTINS:
            BUILTINS[cmd](*args)
        else:
            print(f"{cmd}: command not found")
        

if __name__ == "__main__":
    main()
