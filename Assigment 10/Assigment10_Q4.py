def Even(No):
    ans = []
    for i in range(1, No + 1):
        if i % 2 == 0:
            ans.append(i)
    return ans

def main():
    No = int(input("ENter number : "))

    result = Even(No)

    print("All Even number till ", No, " are : ", result)

if __name__ == "__main__":
    main()