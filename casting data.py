# casting = merubah satu tipe data ke tipe data yang lain 
#tipe data : int , float , str , bool
# catatan khusus data bool
# 0 = false 
# <> 0 = true

# integer 
print("====integer====")
data_int = 9
print("data = ", data_int, " , type = ", type(data_int))
data_float = float(data_int)
data_str =  str(data_int)
data_bool = bool(data_int)

print("data = ", data_float, " , type = ", type(data_float))
print("data = ", data_str, " , type = ", type(data_str))
print("data = ", data_bool, "  ,type = ", type(data_bool))

#float
print("====float====")
data_float = 9.5;
print("data = ", data_float, " , type = ", type(data_float))

data_int = int(data_float)
data_str =  str(data_float)
data_bool = bool(data_float)

print("data = ", data_int, " , type = ", type(data_int))
print("data = ", data_str, " , type = ", type(data_str))
print("data = ", data_bool, "  ,type = ", type(data_bool))
