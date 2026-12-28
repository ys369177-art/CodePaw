print("Enter matrix 1:")
m1 = []
for i in range(2):
        for j in range(2):
        #置於迴圈內，依給定之格式輸出
                print("[%d, %d]: " % (i+1, j+1), end = '')
                m1.append(eval(input()))
    

print("Enter matrix 2:")
m2 = []
for i in range(2):
        for j in range(2):
        #置於迴圈內，依給定之格式輸出
                print("[%d, %d]: " % (i+1, j+1), end = '')
                m2.append(eval(input()))

print("Matrix 1:")
for i in range(4):
        print(m1[i], end=' ')
        if i % 2 == 1:
                print()        

print("Matrix 2:")
for i in range(4):
        print(m2[i], end=' ')
        if i % 2 == 1:
                print()   
print("Sum of 2 matrices:")
#TODO
for i in range(4):
        print(m1[i]+m2[i], end=' ')
        if i % 2 == 1:
                print()   