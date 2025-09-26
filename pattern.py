# A
# A B
# A B C
# A B C D
# A B C D E
# for r in range(1,6):
#     for c in range(r):
#        print(chr(65+c),end='\t')
#     print()

# 1 1 1 1
# 2 2 2 2
# 3 3 3 3
# for r in range(1,4):
#     for c in range(1,5):
#         print(r,end=" ")
#     print()

# 0 1 2 3
# -1 0 1 2
# -2 -1 0 1
# for r in range(0,3):
#     for c in range(0,4):
#         print(c-r,end=" ")
#     print()

# 1 2 3 4
# 5 6 7 8
# 9 10 11 12
# k=1
# for r in range(1,4):
#     for c in range(1,5):
#         print(k,end=" ")
#         k+=1
#     print()

# * * * *
# * * * *
# * * * *
# for r in range(1,4):
#     for c in range(1,5):
#         print("*",end=" ")
#     print()

# * * * * *
# $ $ $ $ $
# * * * * *
# $ $ $ $ $
# * * * * *
# for r in range(1,6):
#     for c in range(1,5):
#         if(r%2==0):
#             print("$",end=" ")
#         else:
#             print("*",end=" ")
#     print()


# * * * *
# $ $ $ $
# * * * *
# $ $ $ $
# @ @ @ @
# for r in range(1,6):
#     for c in range(1,5):
#         if(r%2==0 and r<=4):
#             print("$",end=" ")
#         elif(r>4):
#             print("@",end=" ")
#         else:
#             print("*",end=" ")
#     print()

# * $ * $ *
# * $ * $ *
# * $ * $ *
# * $ * $ *
# * $ * $ *
# for r in range(1,6):
#     for c in range(1,6):
#         if(c%2==0):
#             print("$",end=" ")
#         else:
#             print("*",end=" ")
#     print()

# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
# for r in range(1,6):
#     for c in range(1,r+1):
#         print(c,end=' ')
#     print()

# A B C D
# A B C D
# A B C D
# A B C D
# A B C D
# for r in range(1,6):
#     for c in range(65,69):
#         print(chr(c),end=' ')
#     print()

# *
# * *
# * * *
# * * * *
# * * * * *
# for r in range(1,6):
#     for c in range(1,r+1):
#          print("*",end=" ")
#     print()

# 1
# 2 2
# 3 3 3
# 4 4 4 4
# # 5 5 5 5 5
# for r in range(1,6):
#     for c in range(1,r+1):
#         print(r,end=' ')
#     print()