def Odd(No):
    ans = []
    for i in range(1, No + 1):
        if i % 2 == 1:
            ans.append(i)
    return ans 

def main():
    No = int(input("ENter number : "))

    result = Odd(No)

    print("All Odd number till ", No, " are : ", result)

if __name__ == "__main__":
    main()