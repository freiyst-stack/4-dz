from datetime import datetime

class Person:
    def __init__(self, name, birth_year):
        """
        Конструктор базового класу Особа.
        :param name: ім'я особи
        :param birth_year: рік народження
        """
        self.name = name
        self.birth_year = birth_year

    def age(self):
        """
        Метод для розрахунку віку особи.
        :return: вік особи
        """
        current_year = datetime.now().year
        return current_year - self.birth_year

    def info(self):
        """Метод для виведення інформації про особу."""
        print(f"Ім'я: {self.name}, Вік: {self.age()} років")
class Driver(Person): 
    def __init__(self, name, birth_year, license_number):
        """
        Конструктор класу Водій.
        :param name: ім'я особи
        :param birth_year: рік народження
        :param license_number: номер водійського посвідчення
        """
        super().__init__(name, birth_year)
        self.license_number = license_number

    def info(self):
        """Перевизначений метод для виведення інформації про водія."""
        super().info()
        print(f"Номер водійського посвідчення: {self.license_number}")

    def can_drive(self):
        """
        Метод, який перевіряє, чи може особа керувати транспортним засобом.
        В Україні права можна отримати з 18 років.
        """
        if self.age() >= 18:
            return f"{self.name} може керувати транспортним засобом."
        else:
            return f"{self.name} не може керувати транспортним засобом (вік менше 18 років)."

person1 = Person("Марія", 1990)
driver1 = Driver("Олександр", 1985, "АВ123456")
driver2 = Driver("Іван", 2008, "ВС654321")

print("--- Інформація про особу ---")
person1.info()

print("\n--- Інформація про водіїв ---")
driver1.info()
print(driver1.can_drive())

print()
driver2.info()
print(driver2.can_drive())

print(f"\nВік водія {driver1.name}: {driver1.age()} років")
