prices=[500,1200,800,2500,300]
def apply_discount(price,discount=10):
    return price - (price *  discount / 100)
print("apply_discount(1000)->",apply_discount(1000))
print("apply_discount(1000,25)->",apply_discount(1000,25))



def total(*args):
    return sum(args)

print("total(5,10,15)->",total(5,10,15))

prices=[500,1200,800,2500,300]

above_1000=[price for price in prices if price>1000]
print("aboove 1000:",above_1000)


prices=[500,1200,800,300]

with_gst=list(map(lambda price:round(price*1.18,2),prices))
print("with GST:",with_gst)

below_1000=list(filter(lambda price:price<1000,prices))
print("below 1000:",below_1000)

