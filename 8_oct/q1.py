#create a list of 10 numbers, print the sum of last 4 elements of the list find out the diff between max and min of the list
#insert a number in the list at 6th position , this number must be 1/3rd of number store at fourth position
# apply diff functions: sum(), sorted(numbers)- ascendinng, descending sorted(nummbers, reverse=true))

num = [1, 66, 75, 3, 1, 95, 75, 38, 64, 3]
print(num)
print("sum of the numbers: ", sum(num[6:10]))


#difference between
diff= max(num)-min(num)
print("difference:", diff)

#add 1/3rd of the 4th position number
num.insert(5, num[3]//3)
print("added number:", num)
# add=int(input("enter number to be added on 6th position:" ))
# if add == 1/3*num[3]:
#     num.insert(5, add)
#     print("added number:", num)
# else:
#     print("number is not 1/3rd of number at", num[3])
