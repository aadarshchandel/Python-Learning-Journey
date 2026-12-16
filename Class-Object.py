class Dog:
    species="Canis familiaris" #attribute
    def bark(self): #method
        return"Woof!" 
    def describe(self):#method
        return f"This Dog is a {self.species}"
d1=Dog() #object
d2=Dog()
print(d1.bark())
print(d1.describe())
print(d2.bark())
print(d2.describe())
print(d1 is d2)
print(d1.species,"\n",d2.species)
class Collage:
    name="B.Tech"
    def stream(self):
       return"Computer Science"
    def speciliz(self):
        return f"This is {self.name}, Cyber Security"
    
clg1=Collage()

print(clg1.stream(),clg1.speciliz())

# print(self.name)