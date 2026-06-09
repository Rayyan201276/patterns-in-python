row = 4
column = 4
num = 0
for i in range(1,row+1):
    for j in range(1,i+1):
        num = num + 1
        print(f"{num}", end=" ")
    print()