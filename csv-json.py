# import csv
# import json
# # writting CSV
# rows =[
#     {"name":"Alice","age":22,"city":"Delhi"},
#     {"name":"Bob","age":25,"city":"Mumbai"},
# ]

# with open("people.csv","w",newline="") as f:
#     writer = csv.DictWriter(f,fieldnames=["name","age","city"])
#     writer.writeheader()
#     writer.writerows(rows)
# #Reading CSV 
# with open("people.csv","r",newline="") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(row["name"],row["age"],row["city"])
# #writing JSON
# data = {
#     "name":"Alice",
#     "age":23,
#     "skills":["Python","SQL"],
#     "is_active": True,
# }
# with open("person.json","w") as f:
#     json.dump(data, f, indent=4)

# #Reading JSON
# with open("person.json") as f:
#     loaded = json.load(f)
#     print(loaded)
#     print(loaded["skills"])
# #converting between JSON and Python objects in memory
# json_string = json.dumps(data)
# print(json_string)
# python_obj = json.loads(json_string)
# print(python_obj["name"])