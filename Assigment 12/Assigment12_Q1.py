#Acept one character and check whether it is vowel or consonant

def vowel(i : str):
    if i.lower() in ("a", "e", "i", "o", "u"):
        print("Character is Vowel")
    else:
        print("Character is Consonet")

def main():
    x = str(input("Enter the character : "))

    result = vowel(x)

if __name__ == "__main__":
    main()