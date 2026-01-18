# list 
mylist=[True,True,{"mykey":"myvalue"},False,'string',1.2,'nok','nok','nok','nok']
print(len(mylist))
# elementni chaqirish
print(mylist[1])
# listga elementni qoshish uchun appendan foydalanamiz
mylist.append('string added')
print(mylist)
# oxridagi element o'chrsh uchun pop() agar pop(indeks ) korsatsak o'chrb yuboradi
mylist.pop()
print(mylist)
# listdan aniq ber  elementni o'chrsh uchun removedan foydalanamiz
mylist.remove('nok')
print(mylist)

# listada qandaydr element borligini teskshrsh uchun in operatoridan foydalanamiz

if 'nok' in mylist:
    print('ha bor') 


"""
Tuple - huddi list kabi bir-nechta qiymatlarni bir 
o’zgaruchidan saqlash uchun foydlaniladi. Uning
asosiy farqi u o’zgarmas (immutable) list hioblanadi. 
Tuple qiymati odatiy qovus ichida yoziladi.
"""


coord=(45.57,15.5,4.15,4.15)
print(coord[1])
print(coord.count(4.15))