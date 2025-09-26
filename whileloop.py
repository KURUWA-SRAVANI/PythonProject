#count of digits
# n=int(input("enter the number"))
# count=0
# while n>0:
#     r=n%10
#     n=n//10
#     count+=1
# print(count)

#even sum and odd sum of given number
# n=int(input("enter the number"))
# esum=0
# osum=0
# while n>0:
#     r=n%10
#     n=n//10
#     if r%2==0:
#         esum=esum+r
#     else:
#         osum=osum+r
#
# print(esum,osum)


# palindrome program
# rev=0
# n=int(input("enter the number"))
# temp=n
# while n>0:
#     r=n%10
#     n=n//10
#     rev=rev*10+r
# if rev==temp:
#     print("it is a palindrome")
# else:
#     print("it is  not a palindrome")

#even count and odd count of digits in given number
# n=int(input("enter the number"))
# ecount=0
# ocount=0
# while n>0:
#      r=n%10
#      n=n//10
#      if r%2==0:
#          ecount+=1
#      else:
#          ocount+=1
# print(ecount,ocount)

#  customer bill calculation
# print("1.idly--50")
# print("2.dosa--70")
# print("3.vada--80")
# print("4.puri--60")
# totalbill = 0
# c = "y"
# while c == "y":
#     ch = int(input("enter your choice:"))
#
#     if ch == 1:
#         itemname = "idly"
#         cost = 50
#     elif ch == 2:
#         itemname = "dosa"
#         cost = 70
#     elif ch == 3:
#         itemname = "vada"
#         cost = 80
#     elif ch == 4:
#         itemname = "puri"
#         cost = 60
#     else:
#         print("invalid process")
#         continue

#     print(f"{itemname} cost is:{cost}")
#     qty = int(input("enter the qty:"))
#     billamt = cost * qty
#     print("billamt:", billamt)
#     totalbill += billamt
#     c = input("do you want to the continue:")
# print("totalbill:", totalbill)

"""sum=0
rev=0
n=int(input("enter the number:"))
r=n%10
n=n//10
while n>0:
    x=n%10
    n=n//10
    rev=rev*10+x
    sum+=x
z=rev%10
print(sum-z)"""

"""n=int(input("enter the number:"))
n=n//10
sum=0
while n>=10:
    digit=n%10
    sum=sum+digit
    n=n//10

print("sum of all digits except first and the last digit:",sum)"""


"""order=["idly","vada","puri"]
i=input("enter item name:")
if i in order:
    order.remove(i)
    print(f"{i} is deleted from your orders")
else:
    print("sorry!---- your item is npt available in your list")
print(f"your order is:{order}")"""


print("1.pizza")
print("2.breadstick")
print("3.pasta")
print("4.burger")
print("5.cakes")
print("6.chips")
c="y"
a=[]
while c=="y":
    if c=="y":
        ch=int(input("enter your item:"))
        if ch==1:
            itemname="pizza"
            a.append(itemname)
        elif ch==2:
            itemname="breadstick"
            a.append(itemname)
        elif ch==3:
            itemname="pasta"
            a.append(itemname)
        elif ch==4:
            itemname="burger"
            a.append(itemname)
        elif ch==5:
            itemname="cakes"
            a.append(itemname)
        elif ch==6:
            itemname="chips"
            a.append(itemname)
        else:
            print("invalid choice")
        c=input("do you want to continue(y/n):")
    if c not in ["y","n"]:
        c=input("invalid input,enter y or n Only : ")

print(f"your order is:{a}")

choice="yes"
while choice=="yes":
        choice=input("do you want to modify your order(yes/no):")
        if choice=="yes":
            print("1.add item")
            print("2.delete item")
            print("3.modify item")
            o = int(input("enter your choice:"))
            if o==1:
                print("1.pizza")
                print("2.breadstick")
                print("3.pasta")
                print("4.burger")
                print("5.cakes")
                print("6.chips")
                ch = int(input("enter your choice:"))
                if ch == 1:
                    itemname = "pizza"
                    a.append(itemname)
                elif ch == 2:
                    itemname = "breadstick"
                    a.append(itemname)
                elif ch == 3:
                    itemname = "pasta"
                    a.append(itemname)
                elif ch == 4:
                    itemname = "burger"
                    a.append(itemname)
                elif ch == 5:
                    itemname = "cakes"
                    a.append(itemname)
                elif ch == 6:
                    itemname = "chips"
                    a.append(itemname)
                # d=input("do you want to add any item:(y/n)")
                print(f"your order is:{a}")
            elif o==2:
                 n=input("enter the item name to delete:")
                 if n in a:
                    a.remove(n)
                    print(f"your order is:{a}")
                 else:
                     print(f"sorry!---- your item is not available in your order is :{a}")
            elif o==3:
                 print(f"your order is:{a}")
                 m=input("enter item name to modify:")
                 if m in a:
                    i=a.index(m)
                    x=input("enter item to replace:")
                    a[i]=x
                    print(f"your order is updated:\n {a}")
                 else:
                    print(f"sorry!---- your item is not available in your order  ")
        else:
            print("invalid input")
print("final order is:",a)


