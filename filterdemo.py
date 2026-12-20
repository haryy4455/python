def checkeven(no):
    return (no % 2 == 0) 

def main():
    data = [1,2,3,4,5,6]

    print("Input data:",data)

    fdata = filter(checkeven,data)

    print("Data after filter",fdata)

if __name__ == "__main":
    main()