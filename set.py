"""
Docstring for set
"""
# Set bu takrorlanmaydgan ro'yhat
sonlar={1,1,2,1,3,4}
print(sonlar)
# set ketma ketlikni saqlamaydi
proglangs={'c','python','rust','go'}
print(proglangs)


"""
Set asosan qidirish uchun 
ishlatiladi va juda tez natija
qaytaradi 
agar millionlab element
bolsa ham tez ishlaydi
boshqa type larga qaraganda

"""

#Toplamlar ustida quyidagi operatsiyalarni bajarish mumkin
nums1={1,2,3}
nums2={2,3,4,5}

# union birlashtiradi
print(nums1 | nums2)

# intersection o'xshashlarini oladi 
print(nums1 & nums2)

# diffrence 1-elementga 2-element solishitriladi
print(nums2-nums1)
 