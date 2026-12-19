from collections import deque
class Snake:
    def __init__(self, start=None):
        self.start = start or (GRID_CENTER_X, GRID_CENTER_Y) #выбор нач позиции, если старт передан программа /
        исп его, иначе исп координаты
        self.reset() #метод ресет устанавливает все нач параметры змеи
    def reset(self):
        x,y = self.start #программа получает коорд нач позиции
        self.body = deque([x, y),(x - 1, y), (x - 2, y)]) #тело змеи
        self.direction = (1, 0) #текущее направление движения
        self.next_direction = (1, 0) #след направ
        self.grow_pending = 0 #счетчик отложенного роста
    @property #позволяет обращаться к методу как к обычному атрибуту объекта
    def head(self): #возвращает коор головы
        return self.body[0] #первый эл тела
    def change_direction(self, direction): #метод, кот принимает направление движения
        self.next_direction = direction
GRID_CENTER_X = 14 #нач точка
GRID_CENTER_Y = 10
