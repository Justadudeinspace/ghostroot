import time
import random
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.panel import Panel

console = Console()

SHELLCODE_DISPLAY = [
    r"\x48\x31\xc0\x48\x31\xff\x48\x31\xf6\x48\x31\xd2",
    r"\x4d\x31\xc0\x4d\x31\xc9\x4d\x31\xd2\x4d\x31\xdb",
    r"\x48\xbb\x2f\x62\x69\x6e\x2f\x73\x68\x00\x53\x48",
    r"\x89\xe7\x48\x31\xc0\xb0\x3b\x0f\x05\x90\x90\x90",
]

def inject_payload():
    console.print(Panel("[bold cyan]PHASE 3 — PAYLOAD INJECTION[/bold cyan]", border_style="cyan"))
    time.sleep(0.5)

    console.print("[bold cyan][+][/bold cyan] Reading [dim]assets/payload.dat[/dim]...")
    time.sleep(0.8)

    raw = "4f 62 66 75 73 63 61 74 65 64 20 50 61 79 6c 6f 61 64"
    decoded = bytes.fromhex(raw.replace(" ", "")).decode("utf-8")
    console.print(f"  [dim]RAW    : {raw}[/dim]")
    console.print(f"  [cyan]DECODED: {decoded}[/cyan]\n")
    time.sleep(0.5)

    console.print("[bold cyan][+][/bold cyan] Assembling shellcode segments...\n")
    for line in SHELLCODE_DISPLAY:
        console.print(f"  [dim green]{line}[/dim green]")
        time.sleep(0.2)
    console.print()

    with Progress(
        SpinnerColumn(spinner_name="bouncingBar", style="cyan"),
        TextColumn("[cyan]{task.description}"),
        BarColumn(complete_style="cyan", finished_style="bright_cyan"),
        TextColumn("[dim]{task.percentage:>3.0f}%"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("Injecting into volatile memory...", total=100)
        while not progress.finished:
            progress.advance(task, random.randint(4, 10))
            time.sleep(random.uniform(0.06, 0.13))

    addr = f"0x{random.randint(0x7fff0000, 0x7fffffff):08X}"
    size = random.randint(2048, 8192)
    console.print(f"  [bold cyan][✓][/bold cyan] Loaded → addr: [bold]{addr}[/bold]  size: {size}b")
    console.print(f"  [bold cyan][✓][/bold cyan] Anti-forensic wipe scheduled.\n")
    time.sleep(1)
