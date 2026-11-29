"""Точка входа: игровой цикл."""
import time

from settings import MAP_WIDTH, MAP_HEIGHT, KEYS_TO_WIN, EXIT_OPEN
from maze import create_map, place_objects
from player import Player
from sound import play_sound
from ui import clear_screen, draw, show_win


def play_round(best_steps):
    """Одна партия. Возвращает (рекорд, продолжать_ли_игру)."""
    game_map = create_map(MAP_WIDTH, MAP_HEIGHT)
    (px, py), (fx, fy) = place_objects(game_map, MAP_WIDTH, MAP_HEIGHT)
    player = Player(px, py)
    event = ""

    while True:
        clear_screen()
        draw(game_map, player, best_steps, event)

        if player.under == EXIT_OPEN:
            new_record = best_steps is None or player.steps < best_steps
            if new_record:
                best_steps = player.steps
            show_win(player.steps, best_steps, new_record)
            play_sound("win")
            time.sleep(1.5)
            return best_steps, True

        command = input().strip().lower()
        if command == "quit":
            return best_steps, False
        if command == "res":
            return best_steps, True

        event = ""
        if player.move(game_map, command) and player.pick_key():
            event = f"🔑 Ключ собран! ({player.keys}/{KEYS_TO_WIN})"
            play_sound("key")
            if player.keys == KEYS_TO_WIN:
                game_map[fy][fx] = EXIT_OPEN


def main() -> None:
    best_steps = None
    playing = True
    while playing:
        best_steps, playing = play_round(best_steps)


if __name__ == "__main__":
    main()
