# getting matrix from user 
def matrixinput(x,y):
    matrix=[]
    for i in range(x):
        raw=[]
        for j in range(y):
            raw.append(int(input(f"enter the elements of metrix:")))
        matrix.append(raw)
    return matrix

#display the matrix
def displaymatrix(u,v,max):
    for i in range(u):
        for j in range(v):
            print(max[i][j],end=" ")
        print()

#flipmatrix operation
def flipmatrix(x,y,matrix1):
    for i in range(x):
        for j in range(y):
            if matrix1[i][j]==1:
                matrix1[i][j]=0
            else:
                matrix1[i][j]=1
    displaymatrix(x,y,matrix1)


print("\t\tscore after flipping matrix")
matrix1=[]
matrix2=[]
r1= int(input("enter the no raws of the matrix1:"))
c1= int(input("enter the no columns of the matrix1:"))


print("\nelements of matrix1")
matrix1=matrixinput(r1,c1)
print("\n")
print("the given matrix1 is:")
displaymatrix(r1,c1,matrix1)
print("\n")
print("the value flipped matrix is:")
flipmatrix(r1,c1,matrix1)


        