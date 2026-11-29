"""Генерация лабиринта и расстановка объектов."""
from random import choice, randrange

from settings import (WALL, FLOOR, PLAYER, KEY, EXIT_CLOSED, KEYS_TO_WIN)


def create_map(width: int, height: int) -> list:
    """Создаёт лабиринт алгоритмом поиска в глубину."""
    game_map = [[WALL for _ in range(width + 2)] for _ in range(height + 2)]

    start_x, start_y = 1, 1
    game_map[start_y][start_x] = FLOOR
    stack = [(start_x, start_y)]
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]

    while stack:
        x, y = stack[-1]
        neighbors = []
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 < nx < width + 1 and 0 < ny < height + 1:
                if game_map[ny][nx] == WALL:
                    neighbors.append((nx, ny, dx // 2, dy // 2))

        if neighbors:
            nx, ny, wall_dx, wall_dy = choice(neighbors)
            game_map[y + wall_dy][x + wall_dx] = FLOOR
            game_map[ny][nx] = FLOOR
            stack.append((nx, ny))
        else:
            stack.pop()

    return game_map


def place_objects(game_map: list, width: int, height: int):
    """Ставит игрока, выход и ключи.

    Возвращает (player_x, player_y), (finish_x, finish_y).
    """
    player_x = choice((1, width))
    player_y = choice((1, height))
    finish_x = width if player_x == 1 else 1
    finish_y = height if player_y == 1 else 1

    game_map[player_y][player_x] = PLAYER
    game_map[finish_y][finish_x] = EXIT_CLOSED

    count = 0
    while count != KEYS_TO_WIN:
        x = randrange(1, width + 1)
        y = randrange(1, height + 1)
        if game_map[y][x] == FLOOR:
            game_map[y][x] = KEY
            count += 1

    return (player_x, player_y), (finish_x, finish_y)
