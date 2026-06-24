bills = []
num= int(input("enter the number of entries:"))
for i in range(0,num):
    s= int(input(f"enter the cash entry {i+1} :"))
    bills.append(s)

count5 = 0
count10 = 0

possible = True

for i in bills:

    if i == 5:
        count5 = count5 + 1

    elif i == 10:
        if count5 > 0:
            count5 = count5 - 1
            count10 = count10 + 1
        else:
            possible = False
            break

    elif i == 20:
        if count10 > 0 and count5 > 0:
            count10 = count10 - 1
            count5 = count5 - 1
        elif count5 >= 3:
            count5 = count5 - 3
        else:
            possible = False
            break

if possible:
    print("All customers received correct change.")
else:
    print("Unable to provide change.")