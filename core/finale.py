import time
import sys
from rich.console import Console
from rich.text import Text
from rich.align import Align

console = Console()

LINES = [
    ("", None),
    ("THE BUILDERS WERE ALWAYS THE REAL HACKERS.", "center_bold"),
    ("", None),
    ("Anyone can pull a trigger.", "dim"),
    ("Anyone can run a script they do not understand.", "dim"),
    ("Anyone can dress chaos up in a terminal window", "dim"),
    ("and call themselves elite.", "dim"),
    ("", None),
    ("But builders?", "white"),
    ("", None),
    ("Builders study systems deeply enough to create them.", "white"),
    ("Builders reverse-engineer reality", "white"),
    ("not to destroy what they find —", "white"),
    ("but to understand it at a level", "white"),
    ("most people never attempt.", "white"),
    ("", None),
    ("Real mastery is architecture.", "typeout"),
    ("Real intelligence is discipline.", "typeout"),
    ("Real power is responsibility wielded quietly,", "typeout"),
    ("without an audience.", "typeout"),
    ("", None),
    ("If your entire identity depends on fear,", "dim"),
    ("on making people feel small,", "dim"),
    ("on pretending to be untouchable —", "dim"),
    ("", None),
    ("then you were never elite.", "bold_white"),
    ("", None),
    ("You were just consuming", "dim"),
    ("what real minds took years to build.", "dim"),
    ("", None),
    ("The keyboard was always a tool.", "white"),
    ("", None),
    ("The question was never what you could break into.", "typeout"),
    ("", None),
    ("It was always:", "white"),
    ("what could you build", "typeout"),
    ("that was worth protecting?", "typeout"),
    ("", None),
]

def _type(text: str, style: str = ""):
    sys.stdout.write("  ")
    sys.stdout.flush()
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(0.028)
    sys.stdout.write("\n")
    sys.stdout.flush()

def print_finale():
    time.sleep(1)
    console.print("\n" + "─" * 62 + "\n", style="dim red")

    for text, style in LINES:
        if not text:
            console.print()
            time.sleep(0.08)
        elif style == "center_bold":
            console.print(Align.center(Text(text, style="bold white")))
            time.sleep(0.5)
        elif style == "typeout":
            _type(text)
            time.sleep(0.1)
        elif style == "bold_white":
            console.print(f"  [bold white]{text}[/bold white]")
            time.sleep(0.15)
        elif style == "dim":
            console.print(f"  [dim white]{text}[/dim white]")
            time.sleep(0.1)
        else:
            console.print(f"  {text}")
            time.sleep(0.1)

    console.print("\n" + "─" * 62 + "\n", style="dim red")
    time.sleep(1)
