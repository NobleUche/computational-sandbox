# # contains lu_solve, cholesky_solve, and qr_lstsq
# # actions: will deduce matriz geometry, carry out proper elimination even with edge cases
# import math

# def lu_solver(A):
#     sqr_root_value=math.isqrt(len(A)) # to determine the column and row value
#     if sqr_root_value **2 != len(A):
#         return 1
#     else:
#         L=[]
#         for i in range(len(A)):
#             if i%(sqr_root_value+1):
#                 L[i]=1
#             else:
#                 L[i]=0
#         #A=LU 
#         elimination(A,L)
#     return 0

# def elimination(A,L):
#     columns=math.isqrt(len(A))
#     U=A.copy()
#     for i in range(len(A)):     
#         for j in range(columns):
#             for k in range(columns):
#                 index=i*columns+i
#                 attack_index=i*columns+k
#                 target_index=(i+1)*columns+k
#                 pivot_index=j*columns+j
#                 if A[pivot_index]!=0:
#                     multiplier=A[index+columns]/A[index]
#                     U[target_index]=A[target_index]-(multiplier*A[attack_index])
#                     L[index+columns]=multiplier
#                 elif A[pivot_index]==0:
#                     permutation(A,L)
#                     elimination(A,L) # push to permutation so it's PA=LU
#     return 0

# def permutation(A,L,):
#     columns=math.isqrt(len(A))
#     new_A=A.copy()
#     for i in range(len(A)):
#         for j in range(columns):
#             for k in range(columns):
#                 pivot_index=j*columns+j
#                 next_row_index=(i+1)*columns+k
#                 index= i*columns+j
#                 if pivot_index!=0:
#                     #run diff algo here 
#                 elif pivot_index==0:
#                     #run another algo here


#     return 0