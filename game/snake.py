"""модель змеи и правила передвижения."""
from collections import deque

class Snake:
    """представление змеи в виде набора координат"""
    def __init__(self, start=None):
        self.start = start or (GRID_CENTER_X, GRID_CENTER_Y) #выбор нач позиции, если старт передан программа исп его, иначе исп координаты
        self.reset() #метод ресет устанавливает все нач параметры змеи

    def reset(self):
        x, y = self.start # программа получ коорд нач позиции
        self.body = deque([(x, y), (x - 1, y), (x - 2, y)]) #тело змеи 
        self.direction = (1, 0) #текущее направление движения
        self.next_direction = (1, 0) #след направ
        self.grow_pending = 0 #счетчик отложенного роста

    @property #позволяет обращатьс к методу как к обычному атрибуту объекта
    def head(self): # возвращает коор головы
        return self.body[0] #первый эл тела

    def change_direction(self, direction): # метод кот принимает направление движения
        """изменение направления движения змейки"""
        dx, dy = direction
        if (dx, dy) == (0, 0): #отсутствие движения
            return
        current = self.next_direction #запоминается направление кот было запланировано для след движ
        if (dx, dy) != (-current[0], -current[1]): #запрет на разворот на 180
            self.next_direction = (dx, dy)

    def move(self):
        """движение змейки."""
        self.direction = self.next_direction
        x, y = self.head
        dx, dy = self.direction #направление движения
        new_head = (x + dx, y + dy)
        self.body.appendleft(new_head)
        if self.grow_pending: #программа проверяет есть ли у змейки запланированный рост
            self.grow_pending -= 1
        else:
            self.body.pop() #удаляет посл эл
        return new_head

    def grow(self, amount=1):
        """увеличение длины змейки на требуемое количество ячеек."""
        self.grow_pending += amount #увеличиваеся счетчик отложенного роста

GRID_CENTER_X = 14
GRID_CENTER_Y = 10

