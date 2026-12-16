'''OBJECTS
(1) What is an object
(2) Iterable objects & RANGE
(3) DICTIONARY
(4) Error handling system
'''

import array  # package/module
from math import ceil
print("======= What is Object =======")
# An object has state and method properties
# Everything is object in Python!

print(type("hello world"))
print(type(100))
print(type(True))
print(type(array))
# print(type(math))

# Paradigm > Functional programming & OOP
# OOP 4 concepts > Abstraction | Encapsulation | Inheritance | polimorphism
result1 = ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)  # CALL
print("result2:", result2)

print("======= Error handling system =======")

car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)
except Exception as err:
    print("General error:", err)
# except KeyError as err:
#     print("No origin state property found:", err)
# except AttributeError as err:
#     print("No speed found:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")
