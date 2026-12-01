import sqlite3
from abc import ABC, abstractmethod



class Animal(ABC):
    """Абстрактный базовый класс Animal"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def make_sound(self):
        pass


class Dog(Animal):
    """Класс Dog, наследующий Animal"""

    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def make_sound(self):
        return "гав-гав"

    def __str__(self):
        return f"Собака: {self.name}, возраст {self.age}, порода {self.breed}"


class Cat(Animal):
    """Класс Cat, наследующий Animal"""

    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def make_sound(self):
        return "мяу-мяу"

    def __str__(self):
        return f"Кошка: {self.name}, возраст {self.age}, окрас {self.color}"



class AnimalDB:
    def __init__(self, db_name="animals.db"):
        """Инициализация: создание подключения и таблицы animals"""
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self._create_table()

    def _create_table(self):
        """Создание таблицы animals для хранения разных типов животных"""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS animals (
                id INTEGER PRIMARY KEY,
                name TEXT,
                age INTEGER,
                type TEXT,
                breed TEXT,
                color TEXT
            )
        """)
        self.connection.commit()

    def save(self, animal):
        """
        Сохраняет любое животное в базу данных.
        Определяет тип животного и заполняет соответствующие поля.
        """
        if isinstance(animal, Dog):
            self.cursor.execute(
                "INSERT INTO animals (name, age, type, breed, color) VALUES (?, ?, ?, ?, ?)",
                (animal.name, animal.age, "dog", animal.breed, None)
            )
        elif isinstance(animal, Cat):
            self.cursor.execute(
                "INSERT INTO animals (name, age, type, breed, color) VALUES (?, ?, ?, ?, ?)",
                (animal.name, animal.age, "cat", None, animal.color)
            )
        self.connection.commit()

    def load_all_animals(self):
        """
        Загружает всех животных из базы данных и возвращает список объектов animals
        типа Dog или Cat (полиморфное поведение).
        """
        self.cursor.execute("SELECT * FROM animals")
        rows = self.cursor.fetchall()

        animals = []
        for row in rows:
            if row[3] == "dog":
                dog = Dog(row[1], row[2], row[4])
                animals.append(dog)
            elif row[3] == "cat":
                cat = Cat(row[1], row[2], row[5])
                animals.append(cat)

        return animals

    def close(self):
        """Закрывает соединение с базой данных"""
        self.connection.close()




dog1 = Dog("Рекс", 5, "Овчарка")
dog2 = Dog("Бобик", 3, "Дворняга")
cat1 = Cat("Мурка", 4, "Серая")
cat2 = Cat("Барсик", 2, "Рыжий")


db = AnimalDB()
print("Сохраняем животных в БД:")
print(f"  - {dog1}")
print(f"  - {dog2}")
print(f"  - {cat1}")
print(f"  - {cat2}")

db.save(dog1)
db.save(dog2)
db.save(cat1)
db.save(cat2)

print("\n" + "=" * 50)
print("Загружаем всех животных из БД и вызываем их звуки:")


loaded_animals = db.load_all_animals()
for a in loaded_animals:
    print(a)
    print(f"Звук: {a.make_sound()}")
    print()


db.close()

print("\n" + "=" * 50)
print("Демонстрация полиморфизма вне БД:")


animals_list = [dog1, dog2, cat1, cat2]

for a in animals_list:
    print(f"{a} -> {a.make_sound()}")