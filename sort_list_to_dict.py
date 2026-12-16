students=[
    {"name":"A","marks":80},
    {"name":"B","marks":95},
    {"name":"C","marks":70}
]
students.sort(key=lambda x:x["marks"])
print(students)
students.sort(key=lambda x:x["name"])
print(students)
students.sort(key=lambda x:x["marks"],reverse=True)
print(students)
