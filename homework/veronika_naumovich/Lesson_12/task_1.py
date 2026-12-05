class Flower:
    def __init__(self, name, color, stem_length, price, base_lifelime, freshness):
        self.name = name
        self.color = color
        self.stem_length = stem_length  # см
        self.price = price  # руб
        self.base_lifetime = base_lifelime  # дней
        self.freshness = freshness  # 0..100%

    @property
    def lifetime(self):
        return self.base_lifetime * self.freshness / 100

    def __str__(self):
        return (f"[{self.name}] Цвет: {self.color}, "
                f"Длина: {self.stem_length} см, "
                f"Цена: {self.price} руб., "
                f"Свежесть: {self.freshness}%, "
                f"Остаток жизни: {round(self.lifetime, 1)} дн.")

    def __repr__(self):
        return str(self)


class Rose(Flower):

    def __init__(self, color, stem_length, price=150, freshness=100):
        super().__init__('Rose', color, stem_length, price=price, base_lifelime=7, freshness=freshness)


class Tulip(Flower):

    def __init__(self, color, stem_length, price=80, freshness=100):
        super().__init__("Tulip", color, stem_length, price=price, base_lifelime=5, freshness=freshness)


class Chrysanthemum(Flower):

    def __init__(self, color, stem_length, price=100, freshness=100):
        super().__init__("Chrysanthemum", color, stem_length, price=price, base_lifelime=14, freshness=freshness)


class Lily(Flower):

    def __init__(self, color, stem_length, price=200, freshness=100):
        super().__init__("Lily", color, stem_length, price=price, base_lifelime=10, freshness=freshness)


class Bouquet:

    def __init__(self):
        self.flowers = []

    def add_flower(self, flower):
        self.flowers.append(flower)

    def get_total_cost(self):
        return sum(flower.price for flower in self.flowers)

    def get_average_wilting_time(self):
        if not self.flowers:
            return 0
        return sum(flower.lifetime for flower in self.flowers) / len(self.flowers)

    def sort_by_price(self):
        return sorted(self.flowers, key=lambda flower: flower.price)

    def sort_by_freshness(self):
        return sorted(self.flowers, key=lambda flower: flower.freshness)

    def sort_by_color(self):
        return sorted(self.flowers, key=lambda flower: flower.color)

    def sort_by_stem_length(self):
        return sorted(self.flowers, key=lambda flower: flower.stem_length)

    def find_flower_by_lifetime(self, min_lifetime):
        return list(filter(lambda flower: flower.lifetime >= min_lifetime, self.flowers))

# 1. Создаем цветы


rose1 = Rose("Красный", 50, price=150, freshness=90)
rose2 = Rose("Белый", 40, price=120, freshness=50)
tulip1 = Tulip("Желтый", 30, price=90, freshness=100)
lily1 = Lily("Розовый", 60, price=250, freshness=95)

# 2. Собираем букет

my_bouquet = Bouquet()
my_bouquet.add_flower(rose1)
my_bouquet.add_flower(rose2)
my_bouquet.add_flower(tulip1)
my_bouquet.add_flower(lily1)

# 3. Проверяем стоимость и среднее время

print(f"Стоимость букета: {my_bouquet.get_total_cost()} руб.")
print(f"Среднее время увядания: {my_bouquet.get_average_wilting_time()} дней")

# 4. Проверяем сортировку (например, по цене)

print("--- Сортировка по цене ---")
sorted_flowers = my_bouquet.sort_by_price()
for f in sorted_flowers:
    print(f)

# 5. Проверяем поиск

print("--- Поиск цветов, которые проживут >= 7 дней ---")
long_living = my_bouquet.find_flower_by_lifetime(7)
for f in long_living:
    print(f"{f.name} ({f.color}) - проживет {round(f.lifetime, 1)} дней")
