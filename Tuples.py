# Tuples and Operations on Tuples


'''
 why should we use Tuples ?

 1. Tuples are faster than lists because they are immtable.
 2. Tuples usually consume less memory than lists when storing the same kin of data.
 
 3.Tuples are useful for fixed data
    e.g., storing coordinates, dates, or RGB colors.

         point = (10, 20)
         color = (255, 0, 0)



# Tuples are ordered but immutable collections(cannot be changed after creation)

'''
a = (2, 3, 6, 7, 8)

#print(a[3])
# a[3] = 32  # TypeError: 'tuple' object does not support item assignment


# How do you create single element tuples ?


Tuples = (10, 20, 30)
singleElment = (10,) # Tuples with one element (comma requried)

print(Tuples[3]) # Output: 30


t = (3, 12, 1, 53, 53, 12)

print(t.count(12)) # Output 2
print(t.index(12)) # This  will reture First accrance of 12 (output 1)

'''
Why Use Tuples?

 1.Faster than lists (since they are immutable)
 2.Used as dictionary keys (since they are hashable)
 3.Safe from unintended modifications

'''