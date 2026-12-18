import arithmatic as AR

def main():
    value1 = int(input("Enter first number:"))
    value2 = int(input("Enter Second number:"))

    ans = AR.addition(value1,value2)
    print("Addition is:",ans)

    ans = AR.substraction(value1,value2)
    print("Substraction is:",ans)

if __name__ == "__main__":
    main()