#accept sentence from user and count the vowels

s = input("enter anny sentences: ")
vowels = "A a E e I i O o U u"
count = 0
for char in s:
    if char in vowels:
        count = count+1
print(count)


