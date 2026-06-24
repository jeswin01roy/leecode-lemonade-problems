bills=[]
rs= int(input("enter the amount:"))
if(bills == [] and rs != 5):
    print("insufficent funds,error occured.")
else:
    count5=0
    count10=0
    if(rs==5):
        bills.append(rs)
        count5 = count5 + 1
        print("payment successful,thank you ,visit again")
    elif(rs==10):
        bills.append(rs)
        count10 = count10 + 1
        for i in bills:
            if(i==5):
                bills.pop(i)
                count5 = count5 - 1
                print("payment successful,balance rs 5 has been returned,thank you ,visit again")
                break
            else:
                print("error,out of money")
                break
        
    else:
        bills.append(rs)
        if(count10 > 0 and count5 > 0):
            for j in bills:
                for i in bills:
                    if(j==5 and i== 10 ):
                        bills.pop(j)
                        bills.pop(i)
                        count5 = count5 - 1
                        count10 = count10 -1
                        print("payment successful,balance rs 15 has been returned,thank you ,visit again")
                        break
                    else:
                        print("error,out of money")
                        break
        elif( count5 >= 3):
            ctr=0
            while(ctr < 3):
                for i in bills:
                    if(i==5):
                        bills.pop(i)
                        count5 = count5 - 1
                ctr= ctr + 1
            print("payment successful,balance rs 15 has been returned,thank you ,visit again")
        else:
            print("error,out of money")


        
    
