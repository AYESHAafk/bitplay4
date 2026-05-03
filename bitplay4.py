import math
def powerset(s,ssize):
    powerssie=int(math.pow(2,ssize))
    for outer in range(powerssie):
        for inner in range(ssize):
            if (outer &(1<<inner))>0:
                print(s[inner],end=' ')
        print()

size=(int(input("enter any number: ")))
s=[]

for i in range(size):
    n=int(input('enter element: '))
    s.append(n)


print("\n power set:")
powerset(s,len(s))