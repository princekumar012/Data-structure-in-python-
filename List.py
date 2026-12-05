'''
Introduction To list
 
  Lists are ordered ,mutable(changeable) collection of item

    Creating a List:
'''

numbers = [1, 2, 3, 4, 5]
mixd = [10, "hello", 3.14]

print(numbers,mixd)

# Common List Methods:

list = [1, 2, 3]

list.append(4) # [1, 2, 3, 4] This will change the origanl list
list.insert(1, 99) # [1, 99, 2,  3, 4]
list.remove(2) # [1, 99, 2, 3, 4]
list.pop()     # Removes Last element >[1, 99, 3]
list.reverse() # [3, 99, 1]
list.sort()    #[1, 3, 99]
extra_list = [5 , 6, 7, 8]
list.extend(extra_list)
print(extra_list) # [1, 2, 3, 4, 5, 6, 7, 8] 
     


# List comprehensions(Efficient List Creation)

# Create a list containing the table of 10

a = 5
table = []

for i in range(1, 11):
    table.append(10*i)

# simple method

table = [10*i for i in range(1, 11)]
print(table)

squared = [x**2 for x in range(5)]
print(squared) # Output: [0, 1, 4, 9, 16]