student = {
    "name" : "db",
    "age" : 22,
    "class" : 11,
    "marks" : {
        "physics" : 59,
        "chemistry" : 60,
        "maths" : 72
    }
}

print(list(student.keys()))
print(student.keys())
print(len(list(student.keys())))

print(student.values())

print(student.items())

#no error
print(student.get("name"))

#error
print(student["name"])

student.update({"city" : "jaipur"})

print(student)