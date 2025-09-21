import os
import shutil
import psutil

# only basic commands mentioned in pdf
def run_command(cmd, args):
    try:
        if cmd == "pwd":
            return os.getcwd()

        elif cmd == "ls":
            path = args[0] if args else "."
            return "\n".join(os.listdir(path))

        elif cmd == "cd":
            if not args:
                return "Usage: cd <path>"
            os.chdir(args[0])
            return f"Changed directory to {os.getcwd()}"

        elif cmd == "mkdir":
            if not args:
                return "Usage: mkdir <dirname>"
            os.mkdir(args[0])
            return f"Directory {args[0]} created."

        elif cmd == "rm":
            if not args:
                return "Usage: rm <file/folder>"
            target = args[0]
            if os.path.isdir(target):
                shutil.rmtree(target)
            else:
                os.remove(target)
            return f"Removed {target}"

        elif cmd == "cpu":
            return f"CPU Usage: {psutil.cpu_percent()}%"

        elif cmd == "mem":
            mem = psutil.virtual_memory()
            return f"Memory: {mem.percent}% used"

        elif cmd == "ps":
            processes = []
            for p in psutil.process_iter(['pid', 'name']):
                processes.append(f"{p.info['pid']} {p.info['name']}")
            return "\n".join(processes[:10])

        else:
            return "Error: Command not found."

    except Exception as e:
        return f"Error: {str(e)}"