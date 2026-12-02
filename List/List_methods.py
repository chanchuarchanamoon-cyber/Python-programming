#methods in lists

marks=[10,20,30,40,50]
marks[1]=96
print(marks)

#slicing
marks=[10,20,30,40,50]
print(marks[1:4])  

#maximum and minimum
print(max(marks))
print(min(marks))
#other methods
marks.append(69)
print(marks)
marks.pop(2)
print(marks)
marks.remove(40)
print(marks)
#index and value
marks=[10,20,30,40,50]
print(marks.insert(2,33))
print(marks)