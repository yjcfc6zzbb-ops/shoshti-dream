#!/usr/bin/env python3
"""Shosho ASCII Worlds — crisp, fixed-width terminal art.
Run: python ascii_preview.py [rose|butterfly|cat|galaxy|rain|swing|heart|castle|ocean|house]
No third-party packages required.
"""
from __future__ import annotations
import os
import sys
import time
import shutil

ART = {
"rose": [
"                         .  .",
"                    .  .::::.  .",
"                 .::::::@@@@:::::.",
"               .::::::@@@@@@@@::::::.",
"             .::::::@@@@@##@@@@@::::::.",
"              '::::::@@@@@@@@@@::::::'",
"                 ':::::@@@@@@:::::'",
"                    '::@@@@::'",
"                       ||",
"                 .-----||-----.",
"                /      ||      \\",
"               /       ||       \\",
"                       ||",
"                       ||",
"                  _____||_____",
"                 /      ||     \\",
"                /       ||      \\",
"                       /  \\",
"                      /____\\",
],
"butterfly": [
"             .==-.                 .-==.",
"          .-'  _  '-.           .-'  _  '-.",
"        .'   .' '.   '.       .'   .' '.   '.",
"       /   .'  @  '.   \\     /   .'  @  '.   \\",
"      ;   /  @@@@@  \\   ;   ;   /  @@@@@  \\   ;",
"      |  ;  @@@@@@@  ;  |   |  ;  @@@@@@@  ;  |",
"      ;   \\  @@@@@  /   ;   ;   \\  @@@@@  /   ;",
"       \\   '.  @  .'   /     \\   '.  @  .'   /",
"        '.   '---'   .'       '.   '---'   .'",
"          '-._____.-'           '-._____.-'",
"                  \\               /",
"                   \\      |      /",
"                    '.___|||___.''",
"                         |||",
"                         |||",
"                        / | \\",
"                       '  |  '",
],
"cat": [
"               /\\_/\\\\",
"              ( o.o )",
"               > ^ <",
"          .---.  |  .---.",
"         /     \\ | /     \\",
"        /  .-.  \\|/  .-.  \\",
"        | (   )     (   ) |",
"        \\  '-'  ___  '-'  /",
"         '.__.-'   '-.__.'",
"              /  |  \\",
"          ___/   |   \\___",
"         /       |       \\",
"        /________|________\\",
"             /       \\",
"            /_________\\",
],
"galaxy": [
"                    .       *",
"          *                    .",
"                  .   .",
"             .-~~~~~~~~~-.",
"          .-'  .  *   .    '-.",
"        .'  *    .----.   *    '.",
"       /    .   / .--. \\    .     \\",
"      ;   *    | /    \\ |      *   ;",
"      |   .    ||  @@  ||   .       |",
"      ;        | \\    / |           ;",
"       \\   *    \\ '--' /     .     /",
"        '.   .   '----'   *      .'",
"          '-.     .   .      .-'",
"             '~~~~~~~~~~~~~'",
"       .             *              .",
"                 .",
],
"rain": [
"  |       /       |       \\       |",
"  .       .       :       .       .",
"  :       |       .       |       :",
"  |       :       |       .       |",
"  .       |       :       |       .",
"  :       .       |       :       |",
"  |       |       .       |       :",
"  .       :       |       .       |",
"  :       |       :       |       .",
"  |       .       |       :       |",
"  .       :       .       |       :",
"  :       |       :       .       |",
"  |       .       |       :       .",
" ",
"   S H O S H O",
"  ~~~~~~~~~~~~~~~",
],
"swing": [
"       .                 .       *",
"          _/\\_",
"       _/     \\____",
"     _/   .        \\___",
"    /  .     .         \\",
"   /_____________________\\",
"       ||          ||",
"       ||    ___   ||",
"       ||   /   \\  ||",
" ~~~~~~||~~~~~~~~~~~~~~~~~~~~",
"  ~~~~~~~~~~~~~~~~~~~~~~~~~~~",
],
"heart": [
"      .-******-.   .-******-.",
"    .'        '.'        '.",
"   /                       \\",
"  ;                         ;",
"   \\                       /",
"    '.                   .' ",
"      '-.             .-'",
"         '-.       .-'",
"            '-----'",
],
"castle": [
"              |>>",
"      |>>     |     <<|",
"   ___|_______|_______|___",
"  |  _    _       _    _ |",
"  |_|_|__|_|_____|_|__|_|_|",
"  |      |  ___  |      |",
"  |______|_|___|_|______|",
" /_______________________\\",
],
"ocean": [
"    *        .       *",
" ~~~~~ ~~~~~ ~~~~~ ~~~~~",
"   ~~~~~~~ ~~~~~~~~",
" ~~~~ ~~~~~~~ ~~~~~~~~",
"    ~~~~~ ~~~~~~~~ ~~~~",
" ~~~~~~~~~~~~~~~~~~~~~~",
"   ~~~~~~~ ~~~~~~~~",
" ~~~~~~~~~~~~~~~~~~~~~~",
],
"house": [
"       /\\",
"      /  \\",
"     /____\\",
"    /|    |\\",
"   /_|____|_\\",
"   |  _  _  |",
"   | | || | |",
"   | |____| |",
"   |________|",
"  /__________\\",
],
}
COLORS = {
    "rose": "\033[38;5;211m", "butterfly": "\033[38;5;183m",
    "cat": "\033[38;5;189m", "galaxy": "\033[38;5;117m",
    "rain": "\033[38;5;121m", "swing": "\033[38;5;151m",
    "heart": "\033[38;5;211m", "castle": "\033[38;5;183m",
    "ocean": "\033[38;5;117m", "house": "\033[38;5;222m",
}
RESET = "\033[0m"

def render(name: str, frame: int) -> str:
    lines = list(ART[name])
    if name == "rain":
        glyphs = ".:|/"
        lines = [line.translate(str.maketrans(glyphs, glyphs[frame % 4:] + glyphs[:frame % 4]))
                 if i < 13 else line for i, line in enumerate(lines)]
    elif name == "galaxy" and frame % 2:
        lines = [line.replace(".", "*") if i % 3 == 0 else line for i, line in enumerate(lines)]
    elif name == "cat" and frame % 4 == 2:
        lines[1:3] = ["              ( -.- )", "               > ^ <"]
    elif name == "rose" and frame % 2:
        lines[0] = "                      *  ."
    elif name == "swing" and frame % 2:
        lines[0] = "      *                 .       ."
    elif name == "ocean":
        lines = [line.replace("~", "∿") if i % 2 == frame % 2 else line
                 for i, line in enumerate(lines)]
    elif name == "heart" and frame % 2:
        lines[0] = "      .-******-.   .-******-."
    elif name == "house" and frame % 2:
        lines[5] = "   |  *  *   |"
    return "\n".join(lines)

def main() -> None:
    name = sys.argv[1].lower() if len(sys.argv) > 1 else "rose"
    if name not in ART:
        print("Choose one:", ", ".join(ART))
        raise SystemExit(2)
    width = shutil.get_terminal_size((80, 24)).columns
    art_width = max(map(len, ART[name]))
    if width < art_width:
        print(f"Terminal too narrow: need {art_width} columns, have {width}.")
        raise SystemExit(1)
    try:
        frame = 0
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print(COLORS[name] + render(name, frame) + RESET)
            print("\n  SHOSHO / ASCII WORLDS  ·  CTRL+C TO EXIT")
            frame += 1
            time.sleep(0.65)
    except KeyboardInterrupt:
        print(RESET + "\n")

if __name__ == "__main__":
    main()
