class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return f"{self.name} makes a sound"
class Cat(Animal):
    def speak(self):
        return f"{self.name} say Meow"
class Puppy(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed = breed
    def speak(self):
        base =super().speak
        return f"{base},specifically Woof! ({self.breed})"
cat=Cat("Whiskers")
puppy=Puppy("Rex","Labrador")

print(cat.speak())
print(puppy.speak())
print(isinstance(puppy,Animal))