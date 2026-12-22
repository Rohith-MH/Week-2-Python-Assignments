import json


def read_json_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        print("\\nJSON DATA")
        print(json.dumps(data, indent=4))

    except FileNotFoundError:
        print("The JSON file was not found.")
    except json.JSONDecodeError:
        print("The file does not contain valid JSON.")
    except OSError:
        print("The file could not be read.")


def main():
    filename = input("Enter the JSON file name: ").strip()

    if filename:
        read_json_file(filename)
    else:
        print("Please enter a file name.")


if __name__ == "__main__":
    main()
