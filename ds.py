student={
        "virat":54,
        "rohit":56,
        "jim":55,
        "king":78
    }

name=input("Enter your name")
if name in student:
    print(f"{name} marks  is = {student.get(name)}")
else:
    print("name not found")