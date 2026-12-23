#Function name as ChkGreater, accpt 2 number and print the gretaer number among them 

def ChkGreater(No1, No2):
    if (No1 > No2):
        print("Greater Nummber is : ", No1)
    elif(No2 > No1):
        print("Greater Numbner is : ", No2)
    else:
        print("Both are equal")

def main():
    No1 = int(input("Enter 1st number : "))
    No2 = int(input("Enter 2nd number : "))

    result = ChkGreater(No1, No2)

if __name__ == "__main__":
    main()

