import random
import time
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
from rich.panel import Panel
from rich import box

console = Console()

FAKE_PORTS = [
    (21,   "FTP",      "vsftpd 3.0.3",        "CVE-2021-3246",   "HIGH"),
    (22,   "SSH",      "OpenSSH 7.4",          "CVE-2018-15473",  "MEDIUM"),
    (80,   "HTTP",     "Apache/2.4.49",        "CVE-2021-41773",  "CRITICAL"),
    (443,  "HTTPS",    "nginx/1.14.0",         "CVE-2019-9511",   "HIGH"),
    (445,  "SMB",      "Samba 4.9.1",          "CVE-2017-0144",   "CRITICAL"),
    (3306, "MySQL",    "MySQL 5.7.32",         "CVE-2020-14750",  "HIGH"),
    (8080, "HTTP-ALT", "Jetty 9.4.31",         "CVE-2021-28164",  "MEDIUM"),
    (6379, "Redis",    "Redis 6.0.1",          "CVE-2022-0543",   "CRITICAL"),
]

OS_GUESSES = [
    "Linux 5.4.0-generic (Ubuntu 20.04 LTS)",
    "Linux 4.19.0 (Debian 10 Buster)",
    "Windows Server 2019 Build 17763",
    "FreeBSD 13.1-RELEASE",
]

def run_recon(target: str):
    console.print(Panel(
        f"[bold green]PHASE 1 — RECONNAISSANCE[/bold green]\n[dim]Target: {target}[/dim]",
        border_style="green"
    ))
    time.sleep(0.5)

    with Progress(
        SpinnerColumn(spinner_name="dots", style="green"),
        TextColumn("[green]{task.description}"),
        TimeElapsedColumn(),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("Probing network topology...", total=None)
        time.sleep(1.6)
        progress.update(task, description="Resolving hostname...")
        time.sleep(1.0)
        progress.update(task, description="OS fingerprinting...")
        time.sleep(1.3)
        progress.update(task, description="Mapping attack surface...")
        time.sleep(1.0)

    os_guess = random.choice(OS_GUESSES)
    mac = ":".join(f"{random.randint(0,255):02X}" for _ in range(6))
    rtt = random.randint(2, 18)

    console.print(f"  [bold green][✓][/bold green] Host [bold]UP[/bold]  —  RTT {rtt}ms")
    console.print(f"  [bold green][✓][/bold green] OS  : [cyan]{os_guess}[/cyan]")
    console.print(f"  [bold green][✓][/bold green] MAC : [dim]{mac}[/dim]")
    time.sleep(0.6)

    console.print(f"\n[bold green][+][/bold green] Port sweep 1–65535...\n")

    with Progress(
        SpinnerColumn(spinner_name="line", style="green"),
        TextColumn("[green]{task.description}"),
        BarColumn(complete_style="green", finished_style="bright_green"),
        TextColumn("[dim]{task.percentage:>3.0f}%"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("Scanning...", total=100)
        for i in range(101):
            progress.update(task, completed=i)
            time.sleep(0.035)

    open_ports = random.sample(FAKE_PORTS, k=random.randint(4, 6))
    severity_color = {"CRITICAL": "bold red", "HIGH": "red", "MEDIUM": "yellow"}

    table = Table(
        title="Open Ports", box=box.SIMPLE_HEAVY,
        border_style="green", header_style="bold green"
    )
    table.add_column("PORT",     style="cyan",     width=7)
    table.add_column("SERVICE",  style="white",    width=10)
    table.add_column("VERSION",  style="dim white",width=22)
    table.add_column("CVE",      style="bold red", width=18)
    table.add_column("SEVERITY", width=10)

    for port, service, version, cve, sev in open_ports:
        col = severity_color[sev]
        table.add_row(str(port), service, version, cve, f"[{col}]{sev}[/{col}]")

    console.print(table)
    console.print(f"\n  [bold red][!][/bold red] {len(open_ports)} exploitable vectors identified.\n")
    time.sleep(1)
