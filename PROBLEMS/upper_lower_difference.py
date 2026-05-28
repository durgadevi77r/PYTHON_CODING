str=input("Enter a string : ")
l1=list(str)
lower_count=0
upper_count=0
special=0
for i in l1:
    if i.islower():
        lower_count+=1
    elif i.isupper():
        upper_count+=1
    else:
        if not i.isalnum():  # to check the special character
            special+=1
        
print("Lower Count :",lower_count)
print("Upper Count:",upper_count)
print("Special_char Count:",special)
value=upper_count - lower_count

print(value)
        