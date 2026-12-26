import threading 

def demo():
    print("Inside Demo:",threading.get_ident())

def hello():
    print("Inside hello:",threading.get_ident())    

def main():
    print("Inside main:",threading.get_ident())
    T1 = threading.Thread(target=demo)
    T2 = threading.Thread(target=hello)
    T1.start()
    T2.start()

if __name__ =="__main__":
    main()    