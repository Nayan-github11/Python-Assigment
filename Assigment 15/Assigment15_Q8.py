# lamda fution using map which accept list of number and give list of number divisible by 3 and 5.

Div = lambda X : X % 3 == 0 and X % 5 == 0

def main():
    data = [10,21,15,35,30,32,45,46,75,60]

    print("Elements are : ", data)
    
    Ddata = list(filter(Div, data))

    print("Elements with max length is : ", Ddata)

if __name__ == "__main__":
    main()
