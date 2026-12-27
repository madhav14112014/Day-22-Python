class Parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age

blu = Parrot("Blu", 10)
Tootie = Parrot("Tootie", 15)
print("Blu is a", blu.species, "named", blu.name, "and is", blu.age, "years old.")
print("Tootie is a", Tootie.species, "named", Tootie.name, "and is", Tootie.age, "years old.")