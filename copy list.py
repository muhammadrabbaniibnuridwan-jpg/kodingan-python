#copy list
#menggunakan operator = ( pass by reference )
#b = a


list_a = [1,2,3,4,5]
print(f'list a = {list_a}')

list_b = list_a
print(f'list_b = {list_b}')

list_b[1] = 10
print('\nupdate list_b[1] = 10')
print(f'list_a = {list_a}')
print(f'list_b = {list_b}')

#====== menggunakan method copy ======
#pass by value ( membuat object list baru )
list_c = list_a.copy()
print('\n mengguanakan method copy ')
print(f'list_c = {list_c}')
list_c[1] = 7
print('\n update list_c[1] = 7')
print(f'list_a = {list_a}')
print(f'list_c = {list_c}')


#nested list 
#Method copy
# Hanya copy list bagian luar, list bagian dalam tidak di-copy
# Setiap perubahan data di list bagian dalam maka list hasil 
#copy ikut berubah dan begitu pula sebaliknya

list_a = [1,2]
list_b = [3,4]

list_c = [list_a, list_b]
print(f'list_a = {list_a}')
print(f'list_b = {list_b}')
print(f'list_c = {list_c}')

#menggunakan copy
print('\n menggunakan method copy')
list_d = list_c.copy()
print(f'list_d = {list_d}')

list_a[0] = 5
print('\n merubah list_ a[0] = 5')
print(f'list_a = {list_a}')
print(f'list_c = {list_c}')
print(f'list_d = {list_d}')

