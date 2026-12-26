def CheckEven(no):
    return (no%2==0)

def incerment(no):
    return no+1

def filterX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result

def mapX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
    return Result    

def main():
    Data = [1,2,3,4,5,6]

    print("Input data:",Data)

    FData = list(filterX(CheckEven,Data))

    print("Data after filter:",FData)

    Mdata = list(mapX(incerment,FData))

    print("Data after map:",Mdata)

if __name__ == "__main__":
    main()