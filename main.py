n = int(input("enter the number of rows "))
for i in range (n) :
    for j in range (i+1) :
        print("* " ,end="")
    print()
#activity 2
r = int(input("enter the number of rows "))
number = 1
for i in range (r) :
    for j in range (i+1) :
        print(number ,end='  ')
        number = number +1
    print()
#activity 3
rs = int(input("enter the number of rows "))
if rs % 2 == 0 :
    hdr = int(rs/2)
else :
    hdr = int((rs/2)+1)
space = hdr - 1
# loop for upper half of the pattern
for i in range (1,hdr+1) :
    for j in range (1,space+1) :
        print(end=" ")
    space = space - 1
    num = 1
    for j in range (2*i-1) :
        print(end=str(num))
        num = num +1
    print()
space = 1
# loop for lower half of the pattern
for i in range (1,hdr) :
    for j in range (1,space+1) :
        print(end=" ")
    space = space + 1
    num = 1
    for j in range (2*(hdr-i)-1) :
        print(end=str(num))
        num = num +1
    print()