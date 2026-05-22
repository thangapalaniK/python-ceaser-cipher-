def caesar_cipher(text, shift, mode):
    result = ""

    shift = shift % 26

    for char in text:

        if char.isalpha():

            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')

            position = ord(char) - base

            if mode == "encrypt":
                new_position = (position + shift) % 26
            else:
                new_position = (position - shift) % 26

            new_char = chr(base + new_position)

            result += new_char

        else:
            result += char

    return result


print("=== Caesar Cipher ===")

while True:

    mode = input("Type 'encrypt' or 'decrypt': ").strip().lower()

    if mode == "encrypt" or mode == "decrypt":
        break

    print("Invalid mode. Please type encrypt or decrypt.")


message = input("Enter your message: ")

while True:

    try:
        shift = int(input("Enter shift number (1-25): "))

        if 1 <= shift <= 25:
            break

        print("Shift must be between 1 and 25.")

    except ValueError:
        print("Please enter a valid number.")


output = caesar_cipher(message, shift, mode)

print("\nResult:", output)