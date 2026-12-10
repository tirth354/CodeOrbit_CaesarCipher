
def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("===== CAESAR CIPHER TOOL =====")

message = input("Enter your message: ")
key = int(input("Enter shift key: "))

encrypted = encrypt(message, key)
decrypted = decrypt(encrypted, key)

print("\n--- RESULTS ---")
print("Original Message :", message)
print("Encrypted Message:", encrypted)
print("Decrypted Message:", decrypted)
print("Shift Key        :", key)
