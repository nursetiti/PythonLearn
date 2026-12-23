class Dog:
    def __init__(self, name, age):
        self.name= name;
        self.age = age;
    def bark(self):
        print(f"{self.name}, Says Woof ")

d1= Dog("Nosirat", 13)
d1.bark()