import time
import random
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.table import Table
from rich import box

console = Console()

PERSISTENCE_MECHANISMS = [
    ("Crontab injection",   "/var/spool/cron/root"),
    ("Systemd unit drop",   "/etc/systemd/system/.ghost.service"),
    ("LD_PRELOAD hook",     "/etc/ld.so.preload"),
    ("MOTD backdoor",       "/etc/update-motd.d/99-shadow"),
    ("SSH key implant",     "/root/.ssh/authorized_keys"),
    ("Bashrc hook",         "/root/.bashrc"),
]

def establish_persistence():
    console.print(Panel("[bold magenta]PHASE 4 — SHADOW PERSISTENCE[/bold magenta]", border_style="magenta"))
    time.sleep(0.5)

    with Progress(
        SpinnerColumn(spinner_name="moon", style="magenta"),
        TextColumn("[magenta]{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("Identifying persistence vectors...", total=None)
        time.sleep(1.5)
        progress.update(task, description="Deploying shadow hooks...")
        time.sleep(1.4)
        progress.update(task, description="Erasing deployment artifacts...")
        time.sleep(1.1)

    active = random.sample(PERSISTENCE_MECHANISMS, k=random.randint(3, 5))

    table = Table(
        title="Persistence Deployed",
        box=box.SIMPLE_HEAVY,
        border_style="magenta",
        header_style="bold magenta"
    )
    table.add_column("MECHANISM", style="white",    width=22)
    table.add_column("PATH",      style="dim white", width=38)
    table.add_column("STATUS",    width=10)

    for name, path in active:
        table.add_row(name, path, "[bold green]ACTIVE[/bold green]")

    console.print(table)
    console.print(f"\n  [bold magenta][✓][/bold magenta] {len(active)} hooks active. Survives reboot.\n")
    time.sleep(1)
