#letter counting

def count_letters(message: str):
    count:int = 0
    for character in message:
        if "A" <= character < "Z" or "a" <= character <= "z":
            count += 1

        else:
            count = count 

    return count 

message: str = input("Message: ")

letters:int = count_letters(message)
print("Letters:" , letters)
