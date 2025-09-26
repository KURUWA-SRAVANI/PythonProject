"""emp=["venkat@ibm.com","vishnu@tcs,com","sarma@ibm.com","sai@ibm.com"]
cname=input("enter company name:")
for i in emp:
    ename=i.split("@")
    if ename[1]=="ibm.com":
        print(ename[0])"""

# emp=["venkat@ibm.com","vishnu@tcs,com","sarma@ibm.com","sai@ibm.com"]
# cname=input("enter company name:")
# for i in emp:
#     if cname in i:
#         ename=i.split("@")
#         print(ename[0])




"""pwd=input("enter password:")
lcount=0;ucount=0;dcount=0;scount=0
for i in pwd:
    if i>="a" and i<="z":
        lcount+=1
    elif i>="A" and i<="Z":
        ucount+=1
    elif i>="0" and i<="9":
        dcount+=1
    else:
        scount+=1
print("lcount is :",lcount)
print("ucount is :",ucount)
print("dcount is :",dcount)
print("scount is :",scount)"""


"""pwd=input("enter password:")
lcount=0;ucount=0;dcount=0;scount=0
for i in pwd:
    if i>="a" and i<="z":
        lcount+=1
    elif i>="A" and i<="Z":
        ucount+=1
    elif i>="0" and i<="9":
        dcount+=1
    else:
        scount+=1
if len(pwd)>=8 and len(pwd)<=14:
    if lcount>=1 and ucount>=1 and dcount>=1 and scount>=1:
        print("valid password")
    else:
        print("invalid password")
else:
    print("invalid password")
"""

"""s=input("enter string:")
s1=s[::-1]
print(s1)"""

"""s=input("enter string:")
s1=s[::-1]
if s==s1:
    print("it is palindrome")
else:
    print("it is not a palindrome")"""

# htkt=['112221001','115622053','112221022','185621050','112221029','115622023','116522001']
# ccode=input("enter college code:")
# for i in htkt:
#     if i.startswith(ccode):
#         print(i)
# else:print("sorry..!no hallticket available")


"""htkt = ['112221001', '115622053', '112221022', '185621050', '112221029', '115622023', '116522001']
ccode = input("enter college code:")

found = False
for i in htkt:
    if i.startswith(ccode):
        print(i)
        found = True

if not found:
    print("sorry..!no hallticket available")"""
