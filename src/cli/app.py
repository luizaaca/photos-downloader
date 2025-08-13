from .commands import parse_command, cleanup
from .header import show_header

def show_prompt():
    """
    Displays the command prompt.
    """
    print("> ", end="")

def main():
    """
    Main function of the CLI application.
    """
    try:
        show_header()
        
        while True:
            show_prompt()
            command = input().strip()
            
            if command in ["exit", "quit"]:
                print("Exiting application...")
                cleanup()
                break
            
            if command:
                result = parse_command(command)
                if result:
                    print(result)
                print()  # Blank line after each command
                
    except KeyboardInterrupt:
        print("\n\nExiting application...")
        cleanup()
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        cleanup()

if __name__ == "__main__":
    main()
