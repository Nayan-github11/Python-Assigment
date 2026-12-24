#Programm that accepts marks and display grade 

def grade(n):
    if(n >= 75):
        print("Distinction")
    elif(n >= 60):
        print("Fisrt Class")
    elif(n >= 50):
        print("Second Class")
    else:
        print("Fail")

def main():
    marks = int(input("Enter the Marks : "))

    result = grade(marks)
    
if __name__ == "__main__":
    main()