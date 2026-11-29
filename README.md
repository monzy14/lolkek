# Лабиринт

Консольная игра на Python. Нужно собрать 3 ключа и дойти до выхода.

## Запуск
```
git clone https://github.com/monzy14/lolkek.git
cd lolkek
python main.py
```
Нужен Python 3.8+.

## Управление
- w, a, s, d + Enter - движение
- res + Enter - начать заново
- quit + Enter - выход

## Файлы
- main.py - запуск и игровой цикл
- settings.py - настройки и символы
- maze.py - генерация лабиринта
- player.py - движение игрока, сбор ключей
- ui.py - вывод на экран
- sound.py - звуки (папка sounds/)

## Участники
| Участник | Что делал | Ветка | Файлы |
|----------|-----------|-------|-------|
| Трубинов Николай, ИТ-2 | Карта, генерация, логика игрока, игровой цикл | feature/maze, feature/player | settings.py, maze.py, player.py, main.py |
| Головнин Максим, ИТ-1 | Интерфейс, звук, README | feature/ui-sound | ui.py, sound.py, sounds/, README.md |

Итоговая версия - в ветке main.
