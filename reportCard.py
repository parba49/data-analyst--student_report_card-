#my project1-->task1
student={
    "name":"Parba",
    "math":86,
    "chem":82,
    "phy":88
}

print(student)
print(student["name"])
print(student["phy"])


#my project1-->task2
students2=[
    {"name":"Sajib","math":83,"chem":89,"phy":87},
    {"name":"Niloy","math":75,"chem":80,"phy":78},
    {"name":"Parba","math":86,"chem":82,"phy":88},
    {"name":"Istehad","math":90,"chem":89,"phy":92},
    {"name":"Rifat","math":91,"chem":81,"phy":90},
    
]  
print("Total students:",len(students2))
print(students2)


#my project-->task3
for s in students2:
    s["total"]=s["math"]+s["chem"]+s["phy"]
for s in students2:
    print(s["name"],"-->total:",s["total"])


highest=-1
toper_name=""
for s in students2:
    if s["total"] > highest:
        highest=s["total"]
        topper_name=s["name"]
print("Topper:",topper_name,"with",highest,"marks")


for s in students2:
    print("----- Report Card -----")
    print("Name   :", s["name"])
    print("Math   :", s["math"])
    print("Chemistry:", s["chem"])
    print("Physics:", s["phy"])
    print("Total  :", s["total"])
    print("-----------------------")

print("\nOverall Topper →", topper_name, "with", highest)

