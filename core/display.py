import time
from rich.console import Console
from rich.text import Text
from rich.align import Align

console = Console()

BANNER = r"""
   ▄████  ██░ ██  ▒█████    ██████ ▄▄▄█████▓ ██▀███   ▒█████   ▒█████  ▄▄▄█████▓
  ██▒ ▀█▒▓██░ ██▒▒██▒  ██▒▒██    ▒ ▓  ██▒ ▓▒▓██ ▒ ██▒▒██▒  ██▒▒██▒  ██▒▓  ██▒ ▓▒
 ▒██░▄▄▄░▒██▀▀██░▒██░  ██▒░ ▓██▄   ▒ ▓██░ ▒░▓██ ░▄█ ▒▒██░  ██▒▒██░  ██▒▒ ▓██░ ▒░
 ░▓█  ██▓░▓█ ░██ ▒██   ██░  ▒   ██▒░ ▓██▓ ░ ▒██▀▀█▄  ▒██   ██░▒██   ██░░ ▓██▓ ░
 ░▒▓███▀▒░▓█▒░██▓░ ████▓▒░▒██████▒▒  ▒██▒ ░ ░██▓ ▒██▒░ ████▓▒░░ ████▓▒░  ▒██▒ ░
  ░▒   ▒  ▒ ░░▒░▒░ ▒░▒░▒░ ▒ ▒▓▒ ▒ ░  ▒ ░░   ░ ▒▓ ░▒▓░░ ▒░▒░▒░ ░ ▒░▒░▒░   ▒ ░░
   ░   ░  ▒ ░▒░ ░  ░ ▒ ▒░ ░ ░▒  ░ ░    ░      ░▒ ░ ▒░  ░ ▒ ▒░   ░ ▒ ▒░     ░
 ░ ░   ░  ░  ░░ ░░ ░ ░ ▒  ░  ░  ░    ░        ░░   ░ ░ ░ ░ ▒  ░ ░ ░ ▒    ░
       ░  ░  ░  ░    ░ ░        ░              ░         ░ ░      ░ ░
"""

def print_banner():
    console.print(Text(BANNER, style="bold green"))
    console.print(
        Align.center(Text("v4.2.0  //  AUTONOMOUS INTRUSION FRAMEWORK  //  CLASSIFIED\n", style="dim green"))
    )
    time.sleep(0.5)
