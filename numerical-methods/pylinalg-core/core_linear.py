# contains lu_solve, cholesky_solve, and qr_lstsq
# actions: will deduce matriz geometry, carry out proper elimination even with edge cases
import math

def lu_solver(A):
    sqr_root_value=math.isqrt(len(A)) # to determine the column and row value
    if sqr_root_value **2 != len(A):
        return 1
    else:
        L=[]
        for i in range(len(A)):
            if i%(sqr_root_value+1):
                L[i]=1
            else:
                L[i]=0
        #A=LU 
        permutation(A,L)
    return 0

def elimination(A,L):
    columns=math.isqrt(len(A))
    rows=math.isqrt(len(A))
    U=A.copy()
    for i in range(rows):     
        for j in range(columns-1):
            for k in range(columns):
                pivot_index=i*columns+i
                normal_index=i*columns+k
                target_index=(j+1)*columns+k
    
                multiplier=A[pivot_index+columns]/A[pivot_index]
                U[target_index]=A[target_index]-(multiplier*A[normal_index])
                L[index+columns]=multiplier 
    return 0

def permutation(A,L):
    columns=math.isqrt(len(A))
    rows=math.isqrt(len(A))
    new_A=A.copy()
    for i in range(rows):
        for j in range(columns-1):
            for k in range(columns):
                pivot_index=i*columns+i
                next_row_index=(j+1)*columns+k
                prev_row_index=(j-1)*columns+k
                if A[pivot_index]!=0:
                    elimination(A,L)
                    #run diff algo here 
                elif A[pivot_index]==0:
                    

                    #run another algo here


    return 0