import array as arr

array_num = arr.array("i", [1, 3, 7, 3, 9, 3])
print(array_num)

print("numbert of occurunces of 3 in the array:", array_num.count(3))

print("reversed", array_num[::-1])
array_num.reverse()
print(str(array_num))