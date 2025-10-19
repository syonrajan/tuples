
number=0
list=[]

for i in range(5):
    name=input("name of the group: ")
    size=input("how many people are in the group: ")
    date=input("what was the date: ")
    venue=input("where was it: ")
    medal=input("what type of medal: ")
    group=(name,size,date,venue,medal)
    list.append(group)


for i in range(5):
    print(list[number])
    number=number+1




































