from functools import reduce

checkeven = lambda no:(no % 2 == 0) 
increment = lambda no:no+1
addition = lambda a,b:a+b

def main():
    data = [1,2,3,4,5,6]

    print("Input data:",data)

    fdata = list(filter(checkeven,data))

    print("Data after filter",fdata)

    mdata = list(map(increment,fdata))

    print("Data after map:",mdata)

    rdata = reduce(addition,mdata)

    print("data after reduce",rdata)

if __name__ == "__main__":
    main()