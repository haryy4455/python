from arithmatic import addition,substraction

def main():
    value1 = int(input("Enter first number:"))
    value2 = int(input("Enter Second number:"))

    ans = addition(value1,value2)
    print("Addition is:",ans)

    ans = substraction(value1,value2)
    print("Substraction is:",ans)

if __name__ == "__main__":
    main()