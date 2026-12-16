doors=[]
for i in range(1,101):
    doors.append(False)

for j in range(1,101):
    for i in range(1,101):
        if i%j==0:
            doors[i-1]=not doors[i-1]

for i in doors:
    print("is open:",i)#code of the day
