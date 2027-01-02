#Create a modeul with addition, Substraction, Multiplication and Division and use in main

import Arithematic as ar

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    ans1 = ar.Addition(No1, No2)
    print("Addition is : ", ans1)

    ans2 = ar.Substraction(No1,No2)
    print("Substraction is : ", ans2)

    ans3 = ar.Multiplication(No1, No2)
    print("Multiplication is : ", ans3)

    ans4 = ar.Division(No1, No2)
    print("Division is : ", ans4)

if __name__ == "__main__":
    main()