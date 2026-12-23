characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz '
num_characters = len(characters)

def encrypt(plaintext, key):
    ciphertext = ''
    for character in plaintext:
        if not character == ' ':
            index = characters.find(character)
            if index == -1:
               ciphertext += character
            else:
                new_index = index + key
                if new_index >= num_characters:
                    new_index -= num_characters
                ciphertext += characters[new_index]
    return ciphertext           

def decrypt(ciphertext, key):
    plaintext = ''
    for character in ciphertext:
        if not character == ' ':
            index = characters.find(character)
            if index == -1:
               plaintext += character
            else:
                new_index = index - key
                if new_index < 0:
                    new_index += num_characters
                plaintext += characters[new_index]
    return plaintext     

print()
print('-- CAESER CIPHER PROGRAM --')
print()

print('Do you want to encrypt or decrypt')
user_input = input('e/d: ').lower()
print()

if user_input == 'e':
    print('Encryption Selected')
    print()
    key = int(input('Enter a key (1-53)'))
    text = input('Enter text to encrypt')
    ciphertext = encrypt(text, key)
    print(f'Ciphertext: {ciphertext}')

elif user_input == 'd':
    print('Decryption Selected')
    print()
    key = int(input('Enter a key (1-53)'))
    text = input('Enter text to decrypt')
    plaintext = decrypt(text, key)
    print(f'Plaintext: {plaintext}')
    
else:
    print('user input is invalid')
