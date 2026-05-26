#!/usr/bin/env python3

import argparse
import time
from rich.console import Console

from core.display import print_banner
from core.recon import run_recon
from core.exploit import run_exploit_chain
from core.injector import inject_payload
from core.shadow import establish_persistence
from core.cipher import cipher_sequence
from core.finale import print_finale

console = Console()


def parse_args():
    parser = argparse.ArgumentParser(
        description="GHOSTROOT — Autonomous Intrusion Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--target", type=str, default="192.168.1.1",
        help="Target IP address (default: 192.168.1.1)"
    )
    parser.add_argument(
        "--mode", choices=["stealth", "aggressive", "ghost"], default="ghost",
        help="Execution mode (default: ghost)"
    )
    parser.add_argument(
        "--depth", type=int, default=3, choices=range(1, 6), metavar="1-5",
        help="Exploit chain depth (default: 3)"
    )
    parser.add_argument(
        "--no-banner", action="store_true",
        help="Suppress ASCII banner"
    )
    return parser.parse_args()


def main():
    args = parse_args()

    if not args.no_banner:
        print_banner()

    console.print(f"  [bold green][+][/bold green] Target : [bold cyan]{args.target}[/bold cyan]")
    console.print(f"  [bold green][+][/bold green] Mode   : [bold yellow]{args.mode.upper()}[/bold yellow]")
    console.print(f"  [bold green][+][/bold green] Depth  : [bold red]{args.depth}[/bold red]\n")
    time.sleep(1)

    run_recon(args.target)
    run_exploit_chain(args.depth)
    inject_payload()
    establish_persistence()
    cipher_sequence()
    print_finale()


if __name__ == "__main__":
    main()
