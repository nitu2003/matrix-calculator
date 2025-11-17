import numpy as np 

def get_matrix(prompt):
    print(prompt)

    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print("Enter the matrix values row by row (space separated):")
    matrix=[]
    for _ in range(rows):
        row = list(map(float,input().split()))
        matrix.append(row)

    return np.array(matrix) 


def matrix_calculator():
    print("\n===== MATRIX CALCULATOR USIG NUMPY =====\n")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Matrix Multiplication")
    print("4. Transpose")
    print("5.determinant")
    print("6. Inverse")

    choice = int(input("\nEnter your choice:"))

    if choice in [1,2,3]:
        A= get_matrix("\nEnter Matrix A")
        B= get_matrix("\nEnter Matrix B")


        if choice ==1:
            print("\nA+B =\n", A+B)

        elif choice ==2:
             print("\nA-B=\n",A-B)

        elif choice ==3:
            print("\nA*B=\n ",A@B)

        elif choice ==4:
            A= get_matrix("\nEnter Matrix")
            print("\nTranspose=\n",A.T)          

        elif choice == 5:
             A = get_matrix("\nEnter Square Matrix")
             print("\nDeterminant =", np.linalg.det(A))

        elif choice == 6:
              A = get_matrix("\nEnter Invertible Matrix")
              print("\nInverse =\n", np.linalg.inv(A))

        else:
            print("\nInvalid Choice")


if __name__ =="__main__":
    matrix_calculator()            
