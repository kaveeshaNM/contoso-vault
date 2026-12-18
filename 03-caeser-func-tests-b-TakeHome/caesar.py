ALPHABET_SIZE: int = 26


def shift_char(character:str , key:int) -> str:     #func for shifting 
    if not character.isalpha():
        return character

    if character.isupper():
        first_letter: str = "A"     #if letter is capital.
    else:
        first_letter: str = "a"     #if letter is simple. 

    position: int = ord(character) - ord(first_letter)      #to get the position of that letter relavent to the first letter 

    shifted_position: int = (position + key) % ALPHABET_SIZE    

    shifted_character: str = chr(shifted_position + ord(first_letter))

    return shifted_character 



def encrypt(message:str , key:int )-> str:      #encrypting the message by calling the shift_char func.
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character , key)

    return ciphertext

             
def decrypt(ciphertext: str, key: int) -> str:   #decrypting the message by calling the shift_char func.
    return encrypt(ciphertext, -key)



message: str = input("Message: ")
key:int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

assert plaintext == message     #assertion 