# Program that accepst 2 dgit and print Addition, Substraction, Divison  and Multiplication of both nuber 

def ops(x, y):

    add = lambda x,y : x + y
    print("Addtion is : ", add(x, y))

    sub = lambda x,y : x - y
    print("Substraction is : ", sub(x,y))

    multi = lambda x, y : x * y
    print("Multiplation is : ", multi(x, y))

    div = lambda x, y : x/y if y != 0 else ("undefined")
    print("Division is : ", div(x,y))

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    result = ops(No1, No2)

if __name__ == "__main__":
    main()