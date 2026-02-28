rowSize = int(input("Enter the number of rows: "))
half = (rowSize + 1) // 2


for i in range(1 , half + 1 ):
    print(" " * (half - i ), end="")
    num=1
    for _ in range (2*i -1):
        print(num, end="")
        num+=1
    print()

for i in range(1, half):
    print(" " * i, end="")
    num=1
    for _ in range(2*(half- i)-1):
        print(num, end="")
        num+=1
    print()    

    
