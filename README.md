# Candy Snake 

Candy Snake — классическая игра «Змейка» на Python и Pygame в нежном пастельном стиле.

## Цель проекта 
Проект представляет собой полноценную игру на Python с графическим интерфейсом и возможностью сохранения результатов

## Возможности
- Управление стрелками или WASD.
- Сбор клубники (+10), пончиков (+20) и леденцов (+30).
- Столкновения со стенами и собственным телом отнимают попытку.
- Пауза клавишей Space.
- Перезапуск после окончания игры клавишей Enter.
- Настройка игрока, сложности, скорости и числа попыток через `argparse`.
- Сохранение результатов в `results/results.json`.

## Установка и запуск

Требуется Python 3.10 или новее.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

Пример запуска с параметрами:

```bash
python main.py --player Alex --difficulty hard --attempts 5
python main.py --player Mia --difficulty easy --speed 12
```

Сложности: `easy`, `normal`, `hard`.

## Управление
- Стрелки или WASD — движение.
- Space — пауза.
- Enter — новая игра после Game Over.
- Esc — выход.

## Тестирование

```bash
python -m unittest discover -s tests -v
```

## HTML-документация Sphinx

```bash
sphinx-build -b html docs/source docs/build
```

Откройте `docs/build/index.html` в браузере.

## Структура

- `main.py` — точка входа и обработка аргументов командной строки.
- `game/snake.py` — модель змейки.
- `game/food.py` — создание еды и начисление очков.
- `game/game.py` — состояние и правила игры.
- `game/renderer.py` — графика Pygame.
- `game/settings.py` — настройки и палитра.
- `game/storage.py` — сохранение результатов JSON.
- `tests/` — автоматизированные тесты.
- `docs/` — документация Sphinx.
