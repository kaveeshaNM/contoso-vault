ALPHABET_SIZE = 26

Message: str = input("Message: ")
Key: int = int(input("Key: "))

#shifting each character sent by the encrypt function 
def shift_char (character: str , key: int) -> str:
    if "A" <= character <= "Z":
        shifted :int = ord(character) + key 
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("A"):
            shifted += ALPHABET_SIZE

        cyphertext_char :str = chr(shifted)

    elif "a" <= character <= "z":
        shifted :int = ord(character) + key 
        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("a"):
            shifted += ALPHABET_SIZE

        cyphertext_char :str = chr(shifted)

    else:
        cyphertext_char = character

    return cyphertext_char

#Encryption 
def encrypt (Message: str , Key: int) -> str:
    cyphertext:str = ""
    for character in Message:
        cyphertext += shift_char(character , Key)

    return cyphertext

#Decryption 
def decrypt (cyphertext: str , Key: int) -> str:
    plaintext: str ="" 
    for character in cyphertext:
        plaintext += shift_char(character , -Key)

    return plaintext    


cyphertext = encrypt(Message , Key)
print("Ciphertext:" ,cyphertext)

Plaintext = decrypt(cyphertext , Key)
print("Plaintext:" , Plaintext)

