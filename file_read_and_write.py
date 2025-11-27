def process_text(text):
    # Example modification: convert to uppercase and strip trailing spaces
    return text.upper().rstrip()

def main():
    input_name = input("Enter the filename to read: ").strip()
    output_name = "output.txt"

    try:
        with open(input_name, 'r', encoding='utf-8') as infile:
            content = infile.read()
    except FileNotFoundError:
        print(f"Error: The file '{input_name}' does not exist.")
        return
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{input_name}'.")
        return
    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")
        return

    # Modify the content
    processed = process_text(content)

    try:
        with open(output_name, 'w', encoding='utf-8') as outfile:
            outfile.write(processed)
    except PermissionError:
        print(f"Error: Permission denied when trying to write '{output_name}'.")
        return
    except Exception as e:
        print(f"An unexpected error occurred while writing the file: {e}")
        return

    # Optional extra info
    word_count = len(processed.split())
    print(f"Success: '{output_name}' created. Word count: {word_count}")

if __name__ == "__main__":
    main()
