import json
import os
from colorama import Fore, Style, init

init(autoreset=True)

print(Fore.CYAN + "=" * 55)
print(Fore.YELLOW + "📦 JSON Formatter & Validator")
print(Fore.CYAN + "=" * 55)
def json_stats(data):

    stats = {
        "keys": 0,
        "objects": 0,
        "arrays": 0,
        "depth": 0
    }

    def traverse(obj, depth):

        stats["depth"] = max(stats["depth"], depth)

        if isinstance(obj, dict):

            stats["objects"] += 1
            stats["keys"] += len(obj)

            for value in obj.values():
                traverse(value, depth + 1)

        elif isinstance(obj, list):

            stats["arrays"] += 1

            for item in obj:
                traverse(item, depth + 1)

    traverse(data, 1)

    return stats
while True:

    print("\n1. Validate JSON")
    print("2. Format JSON")
    print("3. Minify JSON")
    print("4. Open JSON File")
    print("5. Exit")

    choice = input("\nChoose an option: ")
    if choice == "1":

        print("\nPaste your JSON (press Enter twice to finish):")

        lines = []

        while True:
            line = input()
            if line == "":
                break
            lines.append(line)

        json_text = "\n".join(lines)

        try:

            json.loads(json_text)

            print(Fore.GREEN + "\n✅ Valid JSON!")

        except json.JSONDecodeError as e:

            print(Fore.RED + "\n❌ Invalid JSON!")
            print(f"Error: {e}")


    elif choice == "2":

        print("\nPaste your JSON (press Enter twice to finish):")

        lines = []

        while True:
            line = input()
            if line == "":
                break
            lines.append(line)

        json_text = "\n".join(lines)

        try:

            data = json.loads(json_text)

            formatted = json.dumps(data, indent=4)

            print("\n📄 Formatted JSON\n")
            print(formatted)
            stats = json_stats(data)

            print(Fore.MAGENTA + "\n📊 JSON Statistics")
            print(Fore.MAGENTA + "-" * 35)
            print(f"Objects : {stats['objects']}")
            print(f"Arrays  : {stats['arrays']}")
            print(f"Keys    : {stats['keys']}")
            print(f"Depth   : {stats['depth']}")

            save = input("\nSave formatted JSON to a file? (y/n): ").lower()

            if save == "y":

                filename = input("Enter output filename (e.g. output.json): ")

                try:

                    with open(filename, "w") as file:

                        file.write(formatted)

                    print(Fore.GREEN + f"\n✅ JSON saved successfully as '{filename}'.")

                except Exception as e:

                    print(f"\n❌ Error saving file: {e}")


        except json.JSONDecodeError as e:

            print(Fore.RED + "\n❌ Invalid JSON!")

            print(f"Error: {e}")


    elif choice == "3":

        print("\nPaste your JSON (press Enter twice to finish):")

        lines = []

        while True:
            line = input()
            if line == "":
                break
            lines.append(line)

        json_text = "\n".join(lines)

        try:

            data = json.loads(json_text)

            minified = json.dumps(data, separators=(",", ":"))

            print("\n📦 Minified JSON\n")

            print(minified)


        except json.JSONDecodeError as e:

            print(Fore.RED + "\n❌ Invalid JSON!")

            print(f"Error: {e}")


    elif choice == "4":

        filename = input("\nEnter JSON file name: ")

        try:

            with open(filename, "r") as file:

                data = json.load(file)

            print("\n✅ File loaded successfully!\n")

            print(json.dumps(data, indent=4))
            stats = json_stats(data)

            size = os.path.getsize(filename)

            print(Fore.MAGENTA + "\n📊 JSON Statistics")
            print(Fore.MAGENTA + "-" * 35)
            print(f"Objects : {stats['objects']}")
            print(f"Arrays  : {stats['arrays']}")
            print(f"Keys    : {stats['keys']}")
            print(f"Depth   : {stats['depth']}")
            print(f"File Size : {size} bytes")


        except FileNotFoundError:

            print(Fore.RED + "\n❌ File not found.")


        except json.JSONDecodeError as e:

            print("\n❌ Invalid JSON file!")

            print(f"Error: {e}")
    elif choice == "5":

        print("\n👋 Thank you for using JSON Formatter!")
        break
    else:

        print("\n❌ Invalid choice.")
        continue