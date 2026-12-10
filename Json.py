# import json

# student = {"name": "Kannu", "age" : 20, "passed": True, "grade": None}

# print(type(student))
# s = json.dumps(student)

# print(s)
# print(type(s))

# import json

# student = {"name": "Kannu", "age" : 20, "passed": True, "grade": None}

# print(type(student))
# s1 = json.loads(s)

# print(s1)
# print(type(s1))
# print(s1['name'])

import json

student = {
    "name": "Kannu",
    "age": 22,
    "skills": ["Python", "Java"]
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Data saved successfully")

import json

with open("student.json", "r") as file:
    data = json.load(file)

print(data)
print(data["name"])
print(data["skills"])