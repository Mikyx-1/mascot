import os
import random
import time

frames = [
    """           ..
          ( '`>
           )(      
         (-'  '.     /
         (     ;/___/
         ( ___,'
          /\\ /\\
""",
    """           ..
          ( '`>
           )(      
         (-'  '.     /
         (     ;____/
         ( ___,'
          /\\ /\\
""",
]

frames = [
    """           ..
          ( '`>
           )(      
         (-'  './     /
         (     ;/----/
         ( ___,'
          /\\ /\\
""",
    """           ..
          ( '`>
           )(      
         (-'  '.__    /
         (     ;/----/
         ( ___,'
          /\\ /\\
""",
    """           ..
          ( '`>
           )(      
         (-'  './     /
         (     ;__---/
         ( ___,'
          /\\ /\\
""",
]


code_lines = [
    'print("quack")',
    "import ducks",
    "duck.type()",
    "while True:",
    "    quack()",
    "def swim():",
    "    pass",
    "duck = Duck()",
]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def animate():
    frame_idx = 0
    char_buffer = ""
    line_idx = 0
    char_idx = 0
    cursor_visible = True
    last_blink = time.time()

    while True:
        clear()

        # 🦆 animate duck
        print(frames[frame_idx % len(frames)])
        print()

        # ⌨️ typing logic
        line = code_lines[line_idx % len(code_lines)]

        if char_idx < len(line):
            char_buffer += line[char_idx]
            char_idx += 1

            # random typing speed (human feel)
            delay = random.uniform(0.05, 0.18)

        else:
            char_buffer += "\n"
            line_idx += 1
            char_idx = 0

            # pause after finishing a line
            delay = random.uniform(0.3, 0.8)

            # keep last 5 lines
            lines = char_buffer.split("\n")
            if len(lines) > 5:
                char_buffer = "\n".join(lines[-5:])

        # ⏱ cursor blinking
        if time.time() - last_blink > 0.5:
            cursor_visible = not cursor_visible
            last_blink = time.time()

        cursor = "█" if cursor_visible else " "

        print(char_buffer + cursor)

        frame_idx += 1
        time.sleep(delay)


animate()
