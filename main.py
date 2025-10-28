
class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.completed = False
    def mark_completed(self):
        self.completed = True
    def show(self):
        status = ("Не виконано", "Виконано")[self.completed]
        print(self.title, "-", status, "(Дедлайн:", self.deadline, ")")

class TaskManager:
    def __init__(self):
        self.tasks = []
    def add_task(self, task):
        self.tasks.append(task)
    def remove_task(self, title):
        self.tasks = list(filter(lambda t: t.title != title, self.tasks))
    def mark_completed(self, title):
        list(map(lambda t: t.mark_completed() if t.title == title else None, self.tasks))
    def show_tasks(self):
        list(map(lambda t: t.show(), self.tasks))


class Product:
    def __init__(self, name, price, available=True):
        self.name = name
        self.price = price
        self.available = available
    def show(self):
        status = {True: "(в наявності)", False: "(нема в наявності)"}
        print(self.name, "-", self.price, "грн", status[self.available])

class Cart:
    def __init__(self):
        self.products = []
    def add_product(self, product):
        self.products += [product] * int(product.available)
    def remove_product(self, name):
        self.products = list(filter(lambda p: p.name != name, self.products))
    def total_price(self):
        return sum(map(lambda p: p.price, self.products))
    def show_cart(self):
        print("Ваш кошик:")
        list(map(lambda p: p.show(), self.products))
        print("Загальна сума:", self.total_price(), "грн")
