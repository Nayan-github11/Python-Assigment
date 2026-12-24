#Programm that accepts number and prints its binary equivalant 

def toBinary(n):
    binArr = []

    while n > 0:
        bit = n % 2
        binArr.append(str(bit))
        n //= 2

    #reverse the string 
    binArr.reverse()
    return " ".join(binArr)

def main():
    No = int(input("Enter the number : "))
    result = toBinary(No)

    print("Binary of", No, " is ", result)


if __name__ == "__main__":
    main()