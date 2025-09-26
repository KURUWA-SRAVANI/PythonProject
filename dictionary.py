"""d={}
ch="y"
while ch=="y":
    pid=input("enter your pid:")
    cost=int(input("enter your cost:"))
    ch=input("enter your choice:")
    d[pid]=cost
print(d)
sum=0
for i in d.values():
    sum+=i
print(f"total bill is:{sum}")"""


"""d={101:"vishnu",102:"yshu",103:"rtiy"}
eid=int(input("enter your id:"))
if eid in d:
   d.pop(eid)
   print(d)
else:
    print("sorry!---- your item is not available in your order")"""


"""d={101:"vishnu",102:"yshu",103:"rtiy"}
empname=input("enter your name:")
for i,j in d.items():
    if j==empname:
         d.pop(i)
         break
print(d)"""

"""d={101:"vishnu",102:"yshu",103:"rtiy"}
ename=input("enter your name:")
for i,j in d.items():
    if j==ename:
        print(i)
        break
else:
    print("sorry!----emp nameis not available")"""

items={"idly":50.0,"dosa":60.0,"vada":120.0,"puri":100.0}
print("1.idly-50.0")
print("2.dosa-60.0")
print("3.vada-120.0")
print("4.puri-100.0")
orders={}
ch="y"
while ch=="y":
    sno=1
    c=int(input("enter your choice:"))
    if c==1:
        itemname="idly"
        cost= 50.0
    elif c==2:
        itemname="dosa"
        cost=60.0
    elif c==3:
        itemname="vada"
        cost=120.0
    elif c==4:
        itemname="puri"
        cost=100.0
    print(f"{itemname} cost is: {cost}")
    qty=int(input("enter  quantity:"))
    billamt=cost*qty
    print("billamt is :",billamt)
    ch=input("do you want to continue(y/n):")
    orders[itemname]=[cost,qty,billamt]
print(orders)
print("sno\t itemname\t cost \t qty \t billamt")
sno=1
for i,j in orders.items():
    cost, qty, billamt = j
    print(sno,'\t',i,"\t",cost,"\t",qty,"\t",billamt)
    sno+=1





