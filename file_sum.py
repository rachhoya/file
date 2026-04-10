file=open("numbers.txt","r")
total=0
for i in file:
    num=int(i.strip())
    total=total+num
print(total)

file2=open("number2.txt","r")
sum=0
content=file2.read()
num=content.split(",")
for i in num:
    sum=sum+int(i)
print(sum)