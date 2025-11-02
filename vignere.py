
def remove_spaces(text):
    return text.replace(" ", "").upper()
def generate_key(plaintext, key):
    key = key.upper()
    new_key = ""
    j = 0
    for i in range(len(plaintext)):
        new_key += key[j]
        j += 1
        if j == len(key):
            j = 0
    return new_key

def encrypt(plaintext, key):
    plaintext = plaintext.upper()
    new_key = generate_key(plaintext, key)
    ciphertext = ""
    for i in range(len(plaintext)):
        cipher_char = chr(((ord(plaintext[i]) - 65 + ord(new_key[i]) - 65) % 26) + 65)
        ciphertext += cipher_char
         
    return ciphertext

def decrypt(ciphertext, key):
    ciphertext = ciphertext.upper()
    new_key = generate_key(ciphertext, key)
    plaintext = ""
    for i in range(len(ciphertext)):
        plain_char = chr(((ord(ciphertext[i]) - 65 - (ord(new_key[i]) - 65) + 26) % 26) + 65)
        plaintext += plain_char
    return plaintext

    
key=remove_spaces(input("Enter the key:"))
plaintext=remove_spaces(input("Enter the plaintext:"))
full_key=generate_key(plaintext,key)
cipher=encrypt(plaintext,full_key)
print("Encrypted=",cipher)
ciphertext=remove_spaces(input("Enter the ciphertext:"))
plain = decrypt(ciphertext,key)
print("decrypted= ",plain)
