#operasi logika boolean 

#nor , or, and, xor

print("===== not ====")
a = True
c = not a
print("data a = ", a)
print("======= not")
print("data c = ", c)

# or (jika slah satu ada true maka hasilnya jadi true)
print("===== or ====")
a = False
b = False
c = a or b
print(a , 'or', b,'=' ,c)
a = False
b = True
c = a or b
print(a , 'or', b, '=' ,c)
a = True
b = False
c = a or b
print(a , 'or', b, '=' ,c)
a = True
b = True
c = a or b
print(a , 'or', b, ' =' ,c)


# and ( jika dua buah nilai true maka hasilnya true)
print("===== and ====")
a = False
b = False
c = a and b
print(a , 'and', b,'=' ,c)
a = False
b = True
c = a and b
print(a , 'and', b, '=' ,c)
a = True
b = False
c = a and b
print(a , 'and', b, '=' ,c)
a = True
b = True
c = a and b
print(a , 'and', b, ' =' ,c)

# xor ( akan treu jika salah satu true)
print("===== xor ====")
a = False
b = False
c = a ^ b
print(a , 'xor', b,'=' ,c)
a = False
b = True
c = a ^ b
print(a , 'xor', b, '=' ,c)
a = True
b = False
c = a ^ b
print(a , 'xor', b, '=' ,c)
a = True
b = True
c = a ^ b
print(a , 'xor', b, ' =' ,c)







