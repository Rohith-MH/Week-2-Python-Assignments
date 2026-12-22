def count_file_details(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        words = content.split()
        lines = content.splitlines()
        characters = len(content)

        print("\\nFILE DETAILS")
        print("Number of words:", len(words))
        print("Number of lines:", len(lines))
        print("Number of characters:", characters)

    except FileNotFoundError:
        print("The file was not found.")
    except OSError:
        print("The file could not be read.")


def main():
    filename = input("Enter the text file name: ").strip()

    if filename:
        count_file_details(filename)
    else:
        print("Please enter a file name.")


if __name__ == "__main__":
    main()
