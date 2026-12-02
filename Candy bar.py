# morgan martin 
# Make change for candy bar 

while True:
# get starting amount and cost ( of candy bar) 
startval = float(input("input starting amount  (x.xx)  "))
cost = float(input("input cost of candy bar   (x.xx)  "))
change = startval - cost
print(f" total change: {change:.2f}")

 # get change 

    if(change >= 1.00) :
        dollars = int (change  //  1.00)
        change = round(change - dollars, 2)
        print(dollars)
        print(change)

    
    if(change >= 0.25) :
        quarters = int(change // 0.25)
        change = round(change % 0.25, 2)
        print(quarters)
        print(change)

    if(change >= 0.10) :    
        dimes = int(change // 0.10)
        change =round(change % 0.10, 2)
        print(dimes)
        print(change)

    if(change >= 0.05) :
        nickels = int(change // 0.05)
        change = round(change % 0.05, 2) 
        print(nickels)
        print(change)
    
    if(change >= 0.01) :
       pennies = int(round(change / 0.01))
       print(pennies)

choice = input("\n do you want to continue? (Y to continue, Q to quit): ").upper()

print("goodbye" )

