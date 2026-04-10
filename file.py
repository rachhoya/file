file=open("text.txt","r")
word="exchange"
line=1
for i in file:
    if word in i:
        print(word,"is in line",line)
    line=line+1




