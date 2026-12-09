a=12000
b=85.0
c="python programming"
d=[10,20,30]
e={"name": "pavithra", "age":25}
f={1,2,3}
g=(100,200,300)
print("Integer:",a, type(a))
print("float:",b, type(b))
print("string:",c, type(c))
print("list:",d, type(d))
print("dictionary:",e,type(e))
print("set:",f,type(f))
print("tuple:",g,type(g))

sales=[12000,0,8500,15000,-200,9800]
for value in sales:
    print(value)


    sales=[1200,0,8500,15000,-200,9800]
    for value in sales:
     if value<=0:
            print("skipped invalid value",value)
            continue
     print("valid sales value:",value)


     sales=[12000,0,8500,15000,-200,9800]
    total=0
    for value in sales:
        if value<=0:
            continue
        total=total+value
        print("added:",value)
        print("running total:",total)
        if total>30000:
            print("total exceeded 30000. stopping loop.")
            break

        sales=[12000,0,8500,15000,-200,9800]

        total=0

        for value in sales:
            if value<=0:
                print("skipped invalid value:",value)
                continue

            total=total+value
            print("running total:",total)

            if total>30000:
                break

            if total>30000:
                print("target reached!")

            elif total ==30000:
                print("target reached exactly!")

                


        
    