num=int(input("Enter the number:"))
temp=num
numLen = 0
while temp>0:
    numLen =  numLen+1
    temp = int(temp/10)
if numLen>=4:
    numLen = int(numLen/2)
    chk=0
    while num>0:
        rem = num%10
        if chk==numLen:
          midone=rem
        elif chk==(numLen-1):
            midtwo=rem  
        num=int(num/10)
        chk=chk+1
    prod=midone*midtwo
    print(prod)
else:
    print("it is not a 4 digit number")
