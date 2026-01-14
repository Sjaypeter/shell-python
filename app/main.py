import sys
import os
import subprocess



BUILTIN_COMMANDS = {
    "exit": lambda: sys.exit(),
    "echo": lambda *args: sys.stdout.write(" ".join(args) + "\n"),
    "type": lambda cmd: handle_type(cmd),
    "pwd": lambda: sys.stdout.write(os.getcwd() + "\n"),
}


def find_executable_in_path(cmd):
    path_dirs = os.environ.get("PATH", "").split(os.pathsep)

    for directory in path_dirs:
        full_path = os.path.join(directory, cmd)

        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    
    return None


def handle_type(cmd):
    if cmd in BUILTIN_COMMANDS:
        sys.stdout.write(f"{cmd} is a shell builtin\n")
        return
    
    full_path = find_executable_in_path(cmd)

    if full_path:
        sys.stdout.write(f"{cmd} is {full_path}\n")
    else:
        sys.stdout.write(f"{cmd}: not found\n")

def run_external_command(cmd, args):
    full_path = find_executable_in_path(cmd)

    if full_path:
        try:
            result = subprocess.run([cmd] + args, capture_output=True, text=True)

            sys.stdout.write(result.stdout)
            sys.stderr.write(result.stderr)
        except Exception as e :
            sys.stdout.write(f"Error executing {cmd}: {e}\n")
    else:
        sys.stdout.write(f"{cmd}: command not found\n") 



def main():
    while True:
        sys.stdout.write("$ ")
        # Captures the user's command in the "cmd" variable
        user_input = input().split()

        cmd = user_input[0]
        args = user_input[1:]

        if cmd in BUILTIN_COMMANDS:
            BUILTIN_COMMANDS[cmd](*args)
        else:
            run_external_command(cmd, args)


if __name__ == "__main__":
    while True:
        main()
