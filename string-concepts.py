str = "MyString"
#index 012345678
l = (len(str))
print("Length of string : ",l)
print(str[0])
print(str[1])
# str[0] = 'T' => Error

#slicing
"""
        syntax :
        str [starting_indx : ending_indx]
"""
str1 = "MyName"
print(str1[1:3])#ending indx is not included => yN will print
print(str1[ :4])# MyNa => will print
print(str1[4: ])# me => will print

#Negative indexing
str2 = "Apple"
#     -5-4-3-2-1
print(str2[-3:-1])






