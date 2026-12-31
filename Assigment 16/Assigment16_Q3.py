# Code that has functon whch add to number after input 

def Add(X, Y):
    return (X  + Y)

def main():
    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    result = Add(A,B)

    print("Addition is : ", result)

if __name__ == "__main__":
    main()