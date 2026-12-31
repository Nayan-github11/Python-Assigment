# Prgram with functin that prints Truve of number is Even or ese False

def Div (No):
    if No % 5 == 0:
        print (True)
    else: 
        print(False)

def main():
    X = int(input("Enter the number : "))

    result = Div(X)

if __name__ == "__main__":
    main()