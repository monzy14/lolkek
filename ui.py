"""Вывод игры на экран."""
import os


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def draw(game_map: list, player, best_steps, event: str = "") -> None:
    best = best_steps if best_steps is not None else "---"
    print(f"\n   🎮 ЛАБИРИНТ 🎮   (Рекорд: {best})")
    for row in game_map:
        print("   " + "".join(row))

    print("   & — вы   + — ключ   Ø — выход   · — пол   пробел — стена")
    print("       ^        🔄 res - начать заново.")
    print("       w        🚪 quit - завершить игру.")
    print("   < a   d >")
    print(f"       s        🔑 Ключей: {player.keys}/3")
    if event:
        print(f"                {event}")
    print("       v")


def show_win(steps: int, best_steps: int, new_record: bool) -> None:
    if new_record:
        print(f"\n   🏆 Победа! Шагов: {steps} — новый рекорд!")
    else:
        print(f"\n   🏆 Победа! Шагов: {steps} (рекорд: {best_steps})")
