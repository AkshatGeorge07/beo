ip=input("Enter:")
while ip!="":
    c=ip[0]
    x=len(ip)
    ip=ip.lstrip(c)
    y=len(ip)
    print(x-y,c,sep=",",end="")
print()
print("Do you want to enter next")



