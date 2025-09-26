# pcost_litre=108.96
# p_amt=300
# litre_count=p_amt/pcost_litre
# print(litre_count)

# p_cost=200
# gst=20
# gst_Amt=p_cost*gst/100
# f_amt=p_cost-gst_Amt
# print(gst_Amt,f_amt)

# loan=500000
# t=4
# int=11.4
# int_amt=loan*t*int/100
# f_amt=loan+int_amt
# emi=f_amt/48
# print(int_amt,f_amt,emi)

# lr=2234
# cr=2456
# units=cr-lr
# tax=0.06
# s_charge=30
# per_unit_amt=3.45
# taxAmt=units*tax/100
# billamt=units*per_unit_amt+taxAmt+s_charge
# print(billamt)

# empid,empname,gender,salary=input("enter the values:").split()
# Anum__sal=int(salary)*12
# print(empid,empname,gender,Anum__sal)

# b_cost=395.25
# qty=float(input("enter the qty:"))
# amt=b_cost*qty
# print(amt)

# doll=float(input("enter the amt:"))
# amt=doll*87.56
# print(amt)

# g_cost=460
# hike=50
# hike_amt=g_cost*hike/100
# g_count=int(input("enter the count:"))
# t_amt=(g_cost+hike_amt)*g_count
# print(t_amt)
# print(hike_amt)

# emp_sal=float(input())
# hike=float(input())
# hike_amt=emp_sal*hike/100
# a_sal=(emp_sal+hike_amt)*12
# print(a_sal,hike_amt)

# market_value=float(input())
# old_stamp=5
# new_stamp=7
# old_amt=market_value*old_stamp/100
# new_amt=market_value*new_stamp/100
# print(old_amt,new_amt,new_amt-old_amt)

# using elif
# print("welcome")
# print("1.idly--50")
# print("2.dosa--50")
# print("3.puri--50")
# print("4.vada--50")
# ch=int(input("enter your choice:"))
# if(ch==1):
#     itemname="idly"
#     cost=50
# elif(ch==2):
#     itemname="dosa"
#     cost=50

# elif(ch==3):
#     itemname="puri"
#     cost=50
# elif(ch==4):
#     itemname="vada"
#     cost=50
# else:
#     print("invalid_item")
#     exit()
# print("itemname is:",itemname)
# print("cost is:",cost)
# qty=int(input("enter the quantity:"))
# billamt=cost*qty
# print("billamt",billamt)
# cgst=2.5
# sgst=2.5
# cgstamt=billamt*cgst/100
# sgstamt=billamt*sgst/100
# totalbill=billamt+cgstamt+sgstamt
# print("cgstamt is",cgstamt)
# print("sgstamt is",sgstamt)
# print("totalbill is",totalbill)
# paidamt=int(input("paidamt is:"))
# print("return_amt is:",paidamt-totalbill)

# using multiple if
# print("welcome")
# print("1.idly--50")
# print("2.dosa--50")
# print("3.puri--50")
# print("4.vada--50")
# ch=int(input("enter your choice:"))
# if(ch==1):
#     itemname="idly"
#     cost=50
# if(ch==2):
#     itemname="dosa"
#     cost=50

# if(ch==3):
#     itemname="puri"
#     cost=50
# if(ch==4):
#     itemname="vada"
#     cost=50
# else:
#     print("invalid_item")
#     exit()
# print("itemname is:",itemname)
# print("cost is:",cost)
# qty=int(input("enter the quantity:"))
# billamt=cost*qty
# print("billamt",billamt)
# cgst=2.5
# sgst=2.5
# cgstamt=billamt*cgst/100
# sgstamt=billamt*sgst/100
# totalbill=billamt+cgstamt+sgstamt
# print("cgstamt is",cgstamt)
# print("sgstamt is",sgstamt)
# print("totalbill is",totalbill)
# paidamt=int(input("paidamt is:"))
# print("return_amt is:",paidamt-totalbill)

a = [5, 9, 6, 2, 7]
sum = 0
for i in a:
    if i % 2 == 0:
        sum += i
    print(sum)

a = [5, 9, 6, 2, 7]
sum = 0
for i in a:
    if i % 2 != 0:
        sum += i
    print(sum)

a = [5, 9, 6, 2, 7]
count = 0
for i in a:
    if i % 2 == 0:
        count += 1
print(count)

a = [5, 9, 6, 2, 7]
count = 0
for i in a:
    if i % 2 != 0:
        count += 1
print(count)

a = [5, 9, 6, 2, 7]
max = 0
for i in a:
    if i > max:
        max = i
print(max)

a = [5, 9, 6, 2, 7]
min = a[0]
for i in a:
    if i < min:
        min = i
print(min)

a = [5, 9, 6, 2, 7]
min = a[0]
max = a[0]
for i in a:
    if i > max:
        max = i
    elif i < min:
        min = i
print(max - min)

a = [5, 9, 6, 2, 7]
n = int(input("enter the number"))
for i in a:
    if i == n:
        print(f"{n} is available")
        exit()
else:
    print(f"{n} is  not available")

    a = [5, 9, 6, 2, 7, 2, 5, 6, 7, 9, 3, 2]
n = int(input("enter the number"))
for i in a:
    x = a.count(n)
print(x)


# c_temp=32
# f_temp=(c_temp*1.8)+32
# print(f_temp)


f_temp=102
c_temp=(f_temp-32)*5/9
print(c_temp)