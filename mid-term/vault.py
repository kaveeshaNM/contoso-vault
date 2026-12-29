from caesar import decrypt, encrypt

#functions
def create_document(
    documents: list[dict],
    title: str,
    body: str,
    key: int,
) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key),
    }
    documents.append(document)

    return document

def check_key (document: dict , key: int) -> bool:       #decrypts the check value with the provided key
    decrypted_Check: str = decrypt(document["check"] , key)
    if decrypted_Check == "CONTOSO-VAULT":
        return True
    else:
        return False

def find_document (documents: list[dict] , number: int) ->  dict | None:
    for document in documents:
        if document["id"] == number:
            return document
    else:
        return None



if __name__ == "__main__":
    documents: list[dict] = []

    while True:
        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")
        choice: str = input("Choice: ")

        if choice == "1":
            title: str = input("Title: ")
            body: str = input("Body: ")

            key: int = int(input("Key: "))
            while not(1 <= key <= 25) :             #check if the key entered is between 1 and 25 
                print("Key must be from 1 to 25.")
                key = int(input("Key: ")) 

            document: dict = create_document(documents, title, body, key)
            number: int = document["id"]
            print(f"Saved document {number}.")

        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")
            else:
                for document in documents:
                    number = document["id"]
                    title = document["title"]
                    print(f"{number}. {title}")

        elif choice == "3":                                                         #read
            ID_ENTERED: int = int(input("ID: "))
            doc_found: dict | None = find_document(documents, ID_ENTERED)           #finds the exact doc and saves it to doc_found
            if doc_found == None:
                print("No such document.")
            else:
                count: int = 0
                while count < 3:
                    KEY_ENTERED: int = int(input("Key: "))
                    STATUS: bool = check_key(doc_found, KEY_ENTERED)                #checks whether the key is correct
                    if STATUS == True:
                        DECRYPTED_BODY: str = decrypt(doc_found["body"], KEY_ENTERED)
                        print("Body:", DECRYPTED_BODY)
                        break                                                       #escapes the while loop 
                    else:
                        print("Wrong key.")
                        count += 1
                if count == 3:
                    print("Too many attempts.")


        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")
