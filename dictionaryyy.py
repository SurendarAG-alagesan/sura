details={
    "name":"vicky",
    "age":"19",
    "clg":"SMVEC",
    "average":65.96,
    "city":"pondy",
    "dept":"IT",
    "class no":227
}
print(details)
print(details.get("clg"))
print(details.keys())
print(details.values())
print(details.items())
print(details.update({"age":"21"}))
print(details.pop("class no"))
print(details.popitem())
print(details.copy())
print(details.fromkeys(["name"],"VICKY"))
print(details.clear())