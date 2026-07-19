#if elif else
'''a=10
b=20
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")
a=10
b=20
if a==b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")

a=10
b=20
if a==b:
    print("less")
elif b<=a:
    print("greater")
else:
    print("true")'''
#and or not
'''a=10
b=20
if a<b and b>a:
    print("less")
elif b==a or b!=a:
    print("greater")
else:
    print("true")
a=10
b=20
if a>=b and b<=a:
    print("less")
elif b==a or b!=a:
    print("greater")
else:
    print("true")
a=10
b=20
if not a<=b and b>=a:
    print("true")
elif not a!=b or b>=a:
    print("false")
else:
    print("both conditions failed")
#is, is not
a=5
if type(a) is int:
    print("true")
elif type(a) is not int:
    print("false")
else:
    print("both are failed")

#in not
a=(1,2,3,4,5,6)
b=(4)
if b in a:
    print("yes")
elif b in a:
    print("no")
else:
    print("both are failed")
a=(1,2,3,4,5,6)
b=(8)
if b in a:
    print("yes")
elif b not in a:
    print("no")
else:
    print("both are failed")'''
#multiple if
'''a=20
b=10
if a>b:
    print("true")
if b<a:
    print("true")
a=20
b=10
if a>b:
    print("true")
if b>a:
    print("true")
a=20
b=10
if a>=b and b<=a:
    print("true")
if b==a or b<=a:
    print("true")
if not b>a:
    print("false")
a=10
b=15
if type(a) is int:
    print("true")
if type(b) is not float:
    print("false")
a=10
b=15
if type(a) is int:
    print("true")
if type(b) is not float:
    print("false")
if type(a) is str:
    print("trrue")
a=(1,2,3,4,5,6)
b=9
if b in a:
    print("true")
if b not in a:
    print("false")
a=(1,2,3,4,5,6)
b=int(input("enter b value:"))
if b in a:
    print("true")
if b not in a:
    print("false")
#nested if
a=8
b=5
if a<b:
    print("true")
    if b<a:
        print("true")

a=8
b=5
if a<b:
    print("true")
    if b<a:
        print("true")
else:
    print("false")
a=10
b=25
if a<b:
    print("true")
    if b<a:
        print("false")
    else:
        print("true")'''
