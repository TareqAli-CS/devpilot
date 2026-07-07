from functions.get_file_content import get_file_content


def main():
    # 1. Test large file (truncation check)
    result = get_file_content("calculator", "lorem.txt")
    print("lorem.txt length:", len(result))
    print("lorem.txt truncated:", "[...File" in result)
    print()

    # 2. Normal file
    print("main.py:")
    print(get_file_content("calculator", "main.py"))
    print()

    # 3. Another file in subdirectory
    print("pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    # 4. Invalid file (system path escape attempt)
    print("/bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    # 5. Non-existent file
    print("does_not_exist.py:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print()


if __name__ == "__main__":
    main()