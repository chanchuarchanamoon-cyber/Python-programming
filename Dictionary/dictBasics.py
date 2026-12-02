students={
    "Name": "Aditi",
    "city": "Pune",
    "age":19,
    
}
print(type(students))
print(students.values())
print(students["age"])
students["city"]="Jaipur"
print(students)
students.pop("age")
print(students)
print(students.items())