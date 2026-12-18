import arithmatic

def main():
    value1 = int(input("Enter first no:"))
    value2 = int(input("Enter second no:"))
    
    ans = arithmatic.addition(value1,value2)
    print("addition is:",ans)

    ans = arithmatic.substraction(value1,value2)
    print("substraction is:",ans)
    
if __name__ == "__main__":
    main()