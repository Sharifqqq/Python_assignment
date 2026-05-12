def task1():
    """Convert float to int and string, display all three."""
    num = float(input("Enter a decimal number: "))
    integer_part = int(num)
    string_part = str(num)
    print(f"Original float: {num}")
    print(f"Converted to integer: {integer_part}")
    print(f'Converted to string: "{string_part}"')


def task2():
    """Extract initials from full name (first and last)."""
    full_name = input("Enter your full name: ").strip()
    parts = full_name.split()
    if len(parts) < 2:
        print("Please enter at least first and last name.")
        return
    first_initial = parts[0][0].upper()
    last_initial = parts[-1][0].upper()
    print(f"Your initials are: {first_initial}.{last_initial}")


def task3():
    """Reverse a string using slicing."""
    text = input("Enter a string: ")
    reversed_text = text[::-1]
    print(reversed_text)


def task4():
    """Extract substring from a given start index to the end."""
    word = input("Enter a word: ")
    start = int(input("Enter starting index: "))
    if start < 0 or start >= len(word):
        print("Index out of range.")
        return
    substring = word[start:]
    print(f'Substring from index {start}: "{substring}"')


def task5():
    """Extract domain from an email address."""
    email = input("Enter an email address: ").strip()
    at_index = email.find('@')
    if at_index == -1:
        print("Invalid email address.")
        return
    domain = email[at_index+1:]
    print(f"Domain: {domain}")


def task6():
    """Swap first and last character of a word."""
    word = input("Enter a word: ").strip()
    if len(word) < 2:
        print("Word must have at least two characters.")
        return
    swapped = word[-1] + word[1:-1] + word[0]
    print(swapped)


def task7():
    """Print numbers from a list, skip multiples of 5, stop if >50."""
    numbers = input("Enter numbers separated by spaces: ").split()
    numbers = [int(x) for x in numbers]
    for num in numbers:
        if num > 50:
            break
        if num % 5 == 0:
            continue
        print(num)


def task8():
    """Check password strength."""
    password = input("Enter a password: ")
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "@#$%&" for c in password)

    if len(password) < 6 or (has_letter and not has_digit and not has_special):
        strength = "Weak"
    elif len(password) >= 8 and has_letter and has_digit and has_special:
        strength = "Strong"
    elif len(password) >= 6 and has_letter and has_digit:
        strength = "Moderate"
    else:
        strength = "Weak"   # fallback for any edge case
    print(f"Password strength: {strength}")


def task9():
    """Reverse every alternate word in a sentence."""
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    result = []
    for i, word in enumerate(words):
        if i % 2 == 1:          # alternate words (2nd, 4th, ...)
            result.append(word[::-1])
        else:
            result.append(word)
    print(" ".join(result))


def main():
    while True:
        print("\n" + "="*40)
        print("Choose a task:")
        print("1  - Float to int and string")
        print("2  - Initials from full name")
        print("3  - Reverse a string")
        print("4  - Substring from index")
        print("5  - Extract domain from email")
        print("6  - Swap first and last character")
        print("7  - Skip multiples of 5, stop if >50")
        print("8  - Password strength checker")
        print("9  - Reverse alternate words")
        print("0  - Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '0':
            print("Goodbye!")
            break
        elif choice == '1':
            task1()
        elif choice == '2':
            task2()
        elif choice == '3':
            task3()
        elif choice == '4':
            task4()
        elif choice == '5':
            task5()
        elif choice == '6':
            task6()
        elif choice == '7':
            task7()
        elif choice == '8':
            task8()
        elif choice == '9':
            task9()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
