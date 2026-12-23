def table(No):
    ans = []
    for i in range(1,11,1):
        ans.append (No * i)
    return ans

def main():
    No = int(input("Enter Number : "))
    result = table(No)

    print("Table of : ", No, " is ", result)

if __name__ == "__main__":
    main()