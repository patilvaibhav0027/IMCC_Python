#accept 2 values S And N . Print square of first N numbers starting from S

s=int(input("S: "))
n=int(input("N: "))

for i in range(s, n):
    print(i ** 2)