import sys


def main():
    while True:
        main_menu()

def main_menu():
    print("----------------------------")
    print("(1.) NEW GAME")
    print("(2.) LOAD GAME")
    print("(3.) Quit")
    print("----------------------------")
    menu_selection = input()
    match menu_selection:
        case "1":
            print("Starting game...")
        case "2":
            print("Loading Game...")
        case "3":
            print("Shutting down...")
            sys.exit()
        case _:
            print("Unknown selection")

if __name__ == "__main__":
    main()
