"""
Task 4: Create a simple assistant bot that can store and manage contacts.
Input errors are handled using the `input_error` decorator.
The bot supports the following commands:
- `hello`: Greets the user.
- `add <name> <phone>`: Adds a new contact or updates an existing contact.
- `change <name> <phone>`: Changes the phone number of an existing contact.
- `phone <name>`: Displays the phone number of a contact.
- `all`: Displays all contacts.
- `close` or `exit`: Exits the bot.
"""
from colorama import Fore

def input_error(func):
    """Decorator to handle input errors for contact management functions."""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return f"{Fore.RED}Enter the argument: <name> <phone>{Fore.RESET}"
        except IndexError:
            return f"{Fore.RED}Enter the argument: <name>{Fore.RESET}"
        except KeyError:
            return f"{Fore.RED}Contact not found.{Fore.RESET}"

    return inner

def parse_input(user_input: str) -> tuple[str, list[str]]:
    """Parse user input into command and arguments."""
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].strip().lower()
    return cmd, parts[1:]

@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Add a new contact with name and phone number to contacts."""
    name, phone = args
    result_message = "Contact added." if name not in contacts else "Contact updated."
    contacts[name] = phone
    return f"{Fore.GREEN}{result_message}{Fore.RESET}"

@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Change the phone number of an existing contact in contacts."""
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return f"{Fore.GREEN}Contact updated.{Fore.RESET}"

@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """Show the phone number of a contact by name."""
    name = args[0]
    return contacts[name]

def show_all(contacts: dict[str, str]) -> str:
    """Show all contacts in the format: {name}: {phone}."""
    result = "\n".join(
        f"{name}: {phone}"
        for name, phone in contacts.items()
    )
    return f"{Fore.GREEN}{result}{Fore.RESET}"

def main():
    contacts = {}

    print(f"{Fore.GREEN}Welcome to the assistant bot!{Fore.RESET}")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print(f"{Fore.GREEN}Good bye!{Fore.RESET}")
            break

        if command == "hello":
            print(f"{Fore.GREEN}How can I help you?{Fore.RESET}")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print(f"{Fore.RED}Invalid command.{Fore.RESET}")

if __name__ == "__main__":
    main()
