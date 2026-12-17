student={
    "name":"vedica rani",
    "subject":{

        "math":"33",
        "sci":"70",
        "che":"75"


    }
}


print(list(student.keys()))
print(list(student.values()))
print(list(student.items()))

pairs=list(student.items())
print(pairs[1])


print(student["name"])
print(student.get("name"))

new_dict = {"city": "ranchi"}

student.update(new_dict)
print(student)