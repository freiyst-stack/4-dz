class Animal:
    def __init__(self, name, age, food):
        """
        Конструктор базового класу Тварина.
        :param name: ім'я тварини
        :param age: вік тварини
        :param food: тип їжі, яку вона споживає (наприклад, м'ясо, трава, всеїдний)
        """
        self.name = name
        self.age = age
        self.food = food

    def eat(self):
        """Спільний метод для всіх тварин - процес харчування."""
        print(f"{self.name} їсть {self.food}.")

    def sleep(self):
        """Спільний метод для всіх тварин - процес сну."""
        print(f"{self.name} спить.")

    def make_sound(self):
        """Цей метод буде перевизначений у підкласах.
        Тут ми можемо визначити загальну поведінку або просто підняти виняток."""
        print(f"{self.name} видає звук.")

    def info(self):
        """Метод для виведення інформації про тварину."""
        print(f"Ім'я: {self.name}, Вік: {self.age}, Їжа: {self.food}")
class Dog(Animal): 
    def __init__(self, name, age, breed):
        super().__init__(name, age, food="м'ясо")
        self.breed = breed
    def make_sound(self):
        print(f"{self.name} гавкає: Гав-гав!")

    def fetch(self):
        print(f"{self.name} приносить палицю!")

    def info(self):
        super().info()
        print(f"Порода: {self.breed}")

class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age, food="м'ясо")
        self.color = color

    def make_sound(self):
        print(f"{self.name} нявкає: Мяу!")
    def climb_tree(self):
        print(f"{self.name} лазить по дереву.")

    def info(self):
        super().info()
        print(f"Колір: {self.color}")

my_dog = Dog("Рекс", 3, "Вівчарка")
my_cat = Cat("Мурка", 2, "Сірий")

print("--- Інформація про тварин ---")
my_dog.info()
print()
my_cat.info()

print("\n--- Поведінка ---")
my_dog.eat()
my_cat.sleep()

print()
my_dog.make_sound()
my_dog.fetch()

print()
my_cat.make_sound()
my_cat.climb_tree()
