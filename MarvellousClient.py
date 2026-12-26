from MarvellousTools import *
CheckEven= lambda no : (no%2==0)
incerment = lambda no: no+1
Addition = lambda a,b:a+b

def main():
    Data = [1,2,3,4,5,6,7,8,9,]

    print("Input data:",Data)

    FData = list(filterX(CheckEven,Data))    #[2,4,6,8]
    print("Data after filter:",FData)

    Mdata = list(mapX(incerment,FData))
    print("Data after map:",Mdata)          #[3,5,7,9]

    Rdata = reduceX(Addition,Mdata)
    print("Data after reduce",Rdata)        #

if __name__ == "__main__":
    main()