"""
Docstring for dict

Dict(dictionary)-boshqa dasturlash tillarida MAP,
object,HashMAP va Associative Array 
nomi bilan tanilgan

ex: 

words = {
    'apple': 'olma',
    'pear': 'nok',
    'banana': 'banan',
}

# o'qish uchun
words['apple']
> 'olma'

words.get('pear')
> 'nok'

words.get('berry')
> None
"""


person1={
"Name":"Abror",
"Fname":"Nabiddinov",
"Age":24,
"Prof":"ASP developer"
}
print(person1["Name"])
print(person1.get('Prof'))



"""
dictdan mahsulotlar soninni sanashda ham ishltishimz mumkin

"""
counter={
    "apple":12,
    "pear":20
}


# appleni o'chrish
del counter["apple"]
counter['orange']=10
# pop bilan o'chrish 
counter.pop('pear')
print(counter)

# neested dict and array

cities=[
    {
        "name":"tashkent",
        "population":2_400_000,
        "coord":(41.29,69.24),
        "is_ancient":True
    },
     {
        "name":"London",
        "population":2_400_000,
        "coord":(11.29,90.24),
        "is_ancient":False
    }
]

print(cities[0])
print(cities[0]["name"])
print(cities[1]['coord'][1])