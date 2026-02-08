import getpass
import sys
import os

# Ensure we can import from src
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from src.password_checker import check_password_strength

def print_banner():
    banner = r"""
    =======================================================
      ____                                          _ 
     |  _ \ __ _ ___ _____      _____  _ __      __| |
     | |_) / _` / __/ __\ \ /\ / / _ \| '__|    / _` |
     |  __/ (_| \__ \__ \\ V  V / (_) | |      | (_| |
     |_|   \__,_|___/___/ \_/\_/ \___/|_|       \__,_|
                                                      
      S T R E N G T H   A N A L Y Z E R   (C L I)
    =======================================================
    """
    print(banner)
    print("    [!] EDUCATIONAL PURPOSE ONLY")
    print("    [!] DEFENSIVE SECURITY TOOL")
    print("    =======================================================\n")

def main():
    try:
        print_banner()
        print("    Enter the password to analyze (input is masked):")
        
        # Use getpass for secure input
        try:
            password = getpass.getpass("    Password: ")
        except getpass.GetPassWarning:
            print("\n    [!] Warning: Password might be visible in this terminal.")
            password = input("    Password: ")

        if not password:
            print("\n    [Error] Input cannot be empty. Please try again.")
            return

        print("\n    Analyzing...", end="\r")
        # Simulate a brief pause or just proceed? No need for fake delay, just speed.
        
        result = check_password_strength(password)
        
        print("    Analysis Complete! ✅                          \n")
        
        # Display Score
        print(f"    STRENGTH: {result['rating'].upper()}")
        print(f"    SCORE:    {result['score']} / {result['max_score']}")
        
        # Visual Bar
        bar = "█" * result['score'] + "░" * (result['max_score'] - result['score'])
        print(f"    LEVEL:    [{bar}]\n")
        
        # Feedback
        print("    [CRITERIA MET]")
        if result['feedback']:
            for item in result['feedback']:
                print(f"    ✔ {item}")
        else:
            print("    - None")
            
        print("\n    [IMPROVEMENTS NEEDED]")
        if result['suggestions']:
            for item in result['suggestions']:
                print(f"    ✖ {item}")
        else:
            print("    ✔ No improvements needed! Good job.")

        # Tips Section
        print("\n    =======================================================")
        print("    TIP: Use a passphrase (e.g., 'CorrectHorseBatteryStaple')")
        print("    for easier memorization and higher entropy.")
        print("    =======================================================\n")

    except KeyboardInterrupt:
        print("\n\n    [!] Operation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n    [Error] An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
