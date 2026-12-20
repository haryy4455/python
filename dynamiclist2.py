def summation(values):
    print("values from summation function:",values)


def main():
    data = []

    size = int(input("Enter no of elements:"))

    print("Pls enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    summation(data)

if __name__ == "__main__":
    main()