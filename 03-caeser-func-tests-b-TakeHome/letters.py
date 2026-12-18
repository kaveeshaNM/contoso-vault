def count_letters(message: str) -> int:    
    count: int = 0
    for character in message:
        if character.isalpha():     #checks whether if the character is a letter
            count += 1

    return count 

message: str = input("Message: ")

letters: int = count_letters(message)
print("Letters:" , letters)
