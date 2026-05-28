salary =  float(input())
rating= float(input())

increment=0

if salary<=0 or (rating<1 or rating >5):
    print("Invalid Input")
else:
    if rating<=3:
        increment = 10/100 * salary

    elif rating <=4:
        increment = 25/100 * salary
        
    else:
        increment = 30/100 * salary
        
if(increment>0):
    print(int(salary+increment))
    

    