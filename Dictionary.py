student = {"name":"alice","age":22,"course":"cs"}
print(student["name"])
student["age"]=23
print(student["age"])
student["grade"]="A"
print(student["grade"])

for key, value in student.items():
    print(key,"->", value)
    print(student.get("email","not found"))
temple={}
squares_dict={x:x**2 for x in range(6)}
print(squares_dict)
prices = {"mango": 1.5,"orange":2.5,"papaya":4.0}
expensive = {item: p for item, p in prices.items() if p> 1.0}
print(expensive)
