import sys
import time

frames = [
    r"""
      __
  ___( o)>      
  \ <_. )    _/
   `---'     |  print("hi")
""",
    r"""
      __
  ___( o)>    
  \ <_  )    _/
   `---'     |  print("hi")
""",
    r"""
      __
  ___( -)>   
  \ <_. )    _/
   `---'     |  print("hi")
""",
    r"""
      __
  ___( o)>    
  \ <_. )    _/
   `---'     |  print("hi_")
""",
    r"""
      __
  ___( o)>    
  \ <_  )    _/
   `---'     |  print("hi__")
""",
]


def render(frame):
    sys.stdout.write("\033[H")  # reset cursor to top
    sys.stdout.write(frame)
    sys.stdout.flush()


try:
    while True:
        for frame in frames:
            render(frame)
            time.sleep(0.25)

except KeyboardInterrupt:
    pass
