print("======= Iterable objects & RANGE =======")
# Iterable objects > string dict tuple list map filter

range_obj = range(3)  # [0,3]
print("arnge_obj:", range_obj)

for letter in "MIT":
    print(f"The letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")

print("======= DICTIONARY =======")
# Dictionary is JSON object!
person = {"name": "Justin", "age": 25, "single": True}
person_obj = dict(name="Justin", age=25, single=True)  # more popular
print(f"the person: {person}")
print(f"the person: {person_obj}")

# method: get()

# name = person_obj["name"]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"the name: {name}, hobby: {hobby} and balance: {balance}")

del person_obj["single"]
for key in person_obj:
    print(f"the key: {key} => value: {person_obj[key]}")
