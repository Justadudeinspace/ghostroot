import time
from rich.console import Console
from rich.panel import Panel

console = Console()

def encrypt_message(msg: str) -> str:
    return "".join(chr(ord(c) + 1) for c in msg)

def cipher_sequence():
    console.print(Panel("[bold yellow]PHASE 5 — CIPHER HANDSHAKE[/bold yellow]", border_style="yellow"))
    time.sleep(0.5)

    plaintext  = "ACCESS GRANTED // ROOT SHELL ACTIVE // OPERATION COMPLETE"
    encrypted  = encrypt_message(plaintext)

    console.print(f"  [dim][+] Plaintext : {plaintext}[/dim]")
    console.print(f"  [yellow][+] Encrypted: {encrypted}[/yellow]")
    console.print(f"  [dim][+] Algorithm : Caesar+1 (classified)[/dim]\n")
    time.sleep(0.8)
    console.print("  [bold yellow][!] Handshake verified. Command channel open.[/bold yellow]\n")
    time.sleep(1)
