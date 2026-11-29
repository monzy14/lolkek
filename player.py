"""Игрок: перемещение и сбор ключей."""
from settings import DIRECTIONS, WALL, PLAYER, FLOOR, KEY


class Player:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.under = FLOOR   # что находится под игроком
        self.steps = 0
        self.keys = 0

    def move(self, game_map: list, command: str) -> bool:
        """Двигает игрока. Возвращает True, если шаг удался."""
        if command not in DIRECTIONS:
            return False
        dx, dy = DIRECTIONS[command]
        new_x, new_y = self.x + dx, self.y + dy
        if game_map[new_y][new_x] == WALL:
            return False

        game_map[self.y][self.x] = self.under
        self.x, self.y = new_x, new_y
        self.under = game_map[new_y][new_x]
        game_map[new_y][new_x] = PLAYER
        self.steps += 1
        return True

    def pick_key(self) -> bool:
        """Подбирает ключ, если игрок стоит на нём."""
        if self.under == KEY:
            self.under = FLOOR
            self.keys += 1
            return True
        return False
