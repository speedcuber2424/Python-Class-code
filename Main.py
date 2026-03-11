class Bird:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def chirp(self):
        return f"{self.name} says Chirp"
    
    def describe(self):
        return f"{self.name} is {self.age} years old."
    
my_bird = Bird("Pixie", 2)
your_bird = Bird("Max", 4)


print(f"{my_bird.name} is {my_bird.age} years old.")
print(your_bird.name)


