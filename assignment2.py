character_list = ["good", "bad", "Evil","Hero", "nobody"]
print(character_list)

print(character_list[1])

character_list[1] = "Saint"

print(character_list)

character_list.remove("Saint")
print(character_list)
print(len(character_list))

dogs = {
    "dog 1": {"name": "Humphrey", "age": 1, "breed": "jack russel"},
    "dog 2": {"name": "Oneil", "age": 1, "breed": "weiner dog"},
    "dog 3": {"name": "Lola", "age": 1, "breed": "german shepherd"},
    "dog 4": {"name": "Daisy", "age": 1, "breed": "weiner dog"},
    "dog 5": {"name": "Max", "age": 2, "breed": "golden retriever", "color": "gold"},
}
print(dogs)
print(len(dogs))

print(dogs["dog 1"]["breed"])

dogs["dog 2"]["breed"] = "small dog"
dogs["dog 2"]["color"] = "brown"

print(dogs)
print(len(dogs))

dogs["dog 1"]["color"] = "white"

print(dogs)
print(len(dogs))

del dogs["dog 1"]["breed"]
print(dogs)
print(len(dogs))


