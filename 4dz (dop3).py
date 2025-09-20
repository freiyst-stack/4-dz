from datetime import datetime

class Vehicle:
    def __init__(self, speed, capacity):
        """
        Конструктор базового класу ТранспортнийЗасіб.
        :param speed: швидкість у км/год
        :param capacity: місткість (кількість пасажирів)
        """
        self.speed = speed
        self.capacity = capacity
        self.distance = 0

    def move(self, hours):
        """
        Метод для переміщення транспортного засобу.
        :param hours: кількість годин у дорозі
        """
        distance_covered = self.speed * hours
        self.distance += distance_covered
        print(f"{self.__class__.__name__} проїхав {distance_covered} км за {hours} годин.")
        print(f"Загальний пробіг: {self.distance} км")

    def info(self):
        """Метод для виведення інформації про транспортний засіб."""
        print(f"{self.__class__.__name__}: Швидкість: {self.speed} км/год, "
              f"Місткість: {self.capacity} пасажирів, Пробіг: {self.distance} км")


class Car(Vehicle):
    def __init__(self, speed, capacity, brand, fuel_type):
        """
        Конструктор класу Автомобіль.
        :param brand: марка автомобіля
        :param fuel_type: тип палива (бензин, дизель, електро)
        """
        super().__init__(speed, capacity)
        self.brand = brand
        self.fuel_type = fuel_type

    def honk(self):
        """Унікальний метод для автомобіля - сигналити"""
        print(f"{self.brand} сигналить: Би-бип!")

    def info(self):
        """Перевизначений метод для виведення інформації"""
        print(f"{self.__class__.__name__}: Швидкість: {self.speed} км/год, "
              f"Місткість: {self.capacity} пасажирів, Пробіг: {self.distance} км")
        print(f"Марка: {self.brand}, Тип палива: {self.fuel_type}")


class Bicycle(Vehicle):
    def __init__(self, speed, capacity, bike_type, gears):
        """
        Конструктор класу Велосипед.
        :param bike_type: тип велосипеда (гірський, шосейний, міський)
        :param gears: кількість передач
        """
        super().__init__(speed, capacity)
        self.bike_type = bike_type
        self.gears = gears

    def ring_bell(self):
        """Унікальний метод для велосипеда - дзвонити"""
        print("Дзень-дзень!")

    def info(self):
        """Перевизначений метод для виведення інформації"""
        print(f"{self.__class__.__name__}: Швидкість: {self.speed} км/год, "
              f"Місткість: {self.capacity} пасажирів, Пробіг: {self.distance} км")
        print(f"Тип: {self.bike_type}, Кількість передач: {self.gears}")


class Airplane(Vehicle):
    def __init__(self, speed, capacity, airline, max_altitude):
        """
        Конструктор класу Літак.
        :param airline: авіакомпанія
        :param max_altitude: максимальна висота польоту
        """
        super().__init__(speed, capacity)
        self.airline = airline
        self.max_altitude = max_altitude
        self.altitude = 0

    def take_off(self):
        """Унікальний метод для літака - зліт"""
        self.altitude = 10000
        print(f"Літак {self.airline} злітає! Висота: {self.altitude} м")

    def land(self):
        """Унікальний метод для літака - посадка"""
        self.altitude = 0
        print(f"Літак {self.airline} приземлився!")

    def info(self):
        """Перевизначений метод для виведення інформації"""
        print(f"{self.__class__.__name__}: Швидкість: {self.speed} км/год, "
              f"Місткість: {self.capacity} пасажирів, Пробіг: {self.distance} км")
        print(f"Авіакомпанія: {self.airline}, Макс. висота: {self.max_altitude} м, "
              f"Поточна висота: {self.altitude} м")


class Boat(Vehicle):
    def __init__(self, speed, capacity, boat_type, displacement):
        """
        Конструктор класу Човен.
        :param boat_type: тип човна (яхта, катер, вітрильник)
        :param displacement: водотоннажність
        """
        super().__init__(speed, capacity)
        self.boat_type = boat_type
        self.displacement = displacement

    def anchor(self):
        """Унікальний метод для човна - кидати якір"""
        print(f"{self.boat_type} кидає якір!")

    def move(self, hours):
        """Перевизначений метод переміщення для човна"""
        distance_covered = self.speed * hours * 0.8
        self.distance += distance_covered
        print(f"Човен проплив {distance_covered:.1f} км за {hours} годин (з урахуванням течії).")
        print(f"Загальна відстань: {self.distance} км")

    def info(self):
        """Перевизначений метод для виведення інформації"""
        print(f"{self.__class__.__name__}: Швидкість: {self.speed} км/год, "
              f"Місткість: {self.capacity} пасажирів, Пробіг: {self.distance} км")
        print(f"Тип: {self.boat_type}, Водотоннажність: {self.displacement} т")


car = Car(120, 5, "Toyota", "бензин")
bicycle = Bicycle(25, 1, "гірський", 21)
airplane = Airplane(800, 200, "Ukraine International", 12000)
boat = Boat(40, 8, "яхта", 5.2)

print("=== ДЕМОНСТРАЦІЯ РОБОТИ ТРАНСПОРТНИХ ЗАСОБІВ ===\n")
vehicles = [car, bicycle, airplane, boat]

for vehicle in vehicles:
    print("-" * 50)
    vehicle.info()
    vehicle.move(2)
    
    if isinstance(vehicle, Car):
        vehicle.honk()
    elif isinstance(vehicle, Bicycle):
        vehicle.ring_bell()
    elif isinstance(vehicle, Airplane):
        vehicle.take_off()
    elif isinstance(vehicle, Boat):
        vehicle.anchor()
    
    print()

print("=== ДОДАТКОВА ДЕМОНСТРАЦІЯ ===\n")


print("Тестуємо автомобіль:")
car.info()
car.move(1)
car.honk()

print("\nТестуємо велосипед:")
bicycle.info()
bicycle.move(3)
bicycle.ring_bell()

print("\nТестуємо літак:")
airplane.info()
airplane.take_off()
airplane.move(1)
airplane.land()

print("\nТестуємо човен:")
boat.info()
boat.move(2)
boat.anchor()
