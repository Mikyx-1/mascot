import os
import time

# TODO: Make this look like real keyboard

frames = [
    r"""
    ..
   ( '`>
    )(          
  _(___)_____
 [___________]   print("hi__")
""",
    r"""
    ..
   ( '`>
    )(          
  _(___`_____
 [___________]   print("hi__█")
""",
    r"""
    ..
   ( '`>
    )(          
  _`___)_____
 [___________]   print("hi__")
""",
    r"""
    ..
   ( '`>
    )(          
  _(____`____
 [___________]   print("hi__█")
""",
]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def animate():
    i = 0
    while True:
        clear()
        print(frames[i % len(frames)])
        i += 1
        time.sleep(0.3)


animate()
