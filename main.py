import sys
from commands import run_command
from utils import parse_input
from ai_interpreter import interpret_nl_command

def main():
    print("=== Python Command Terminal ===")
    print("Type 'exit' to quit. Try natural language too!")
    
    while True:
        try:
            user_input = input(">> ")

            if user_input.strip().lower() == "exit":
                print("Goodbye!")
                break

            # Try AI interpreter first
            ai_cmd = interpret_nl_command(user_input)
            if ai_cmd:
                cmd, args = ai_cmd
                output = run_command(cmd, args)
                print(output)
                continue

            # Normal command mode
            cmd, args = parse_input(user_input)
            if cmd:
                output = run_command(cmd, args)
                print(output)

        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
