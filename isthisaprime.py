lower=int(input("Enter a lower range:"))
upper=int(input("Enter a upper range:"))

print(lower,"this is the lower range",upper,"this is the upper range")
for n in range(lower,upper+1):
    if n>1:
        for i in range(2,n):
            if n%i==0:
                break
        else:
            print(n)