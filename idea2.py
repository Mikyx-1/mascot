import os
import time

frame1 = """
./
./
"""

frame2 = """
.__
./
"""

frame3 = """
./
.__
"""

frames = [frame1, frame2, frame3]

while True:
    for frame in frames:
        os.system("cls" if os.name == "nt" else "clear")  # clear terminal
        print(frame)
        time.sleep(0.2)  # control speed
