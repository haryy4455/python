def main():
    data = []

    size = int(input("Enter no of elements:"))

    print("Pls enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    print("User entered data:",data)

if __name__ == "__main__":
    main()