temp=int(input("enter temperature in c:"))
if temp<20:
    status="cold"
elif temp<=30:
    status="normal"
else:
    status="hot"
    fahrenheit=(temp*9/5)+32
    print("temperature in fahrenheit:")