import socket
import sys
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.panel import Panel
from rich.text import Text

# Initialize Rich Console
console = Console()

def print_banner():
    banner_text = Text("SIMPLE PORT SCANNER", style="bold cyan")
    panel = Panel(
        banner_text,
        subtitle="[dim]Scanning made beautiful[/dim]",
        border_style="blue",
        expand=False
    )
    console.print(panel)

def get_target():
    target_input = console.input("[bold yellow]Enter the target IP address or URL to scan: [/bold yellow]")
    try:
        with console.status("[bold green]Resolving hostname...[/bold green]", spinner="dots"):
            target = socket.gethostbyname(target_input)
        console.print(f"[bold green]✔ Target resolved to:[/bold green] [cyan]{target}[/cyan]")
        return target
    except socket.gaierror:
        console.print("[bold red]❌ Hostname could not be resolved.[/bold red]")
        sys.exit()

def get_ports():
    try:
        start_port = console.input("[bold yellow]Enter starting port (default 1): [/bold yellow]")
        if not start_port:
            start_port = 1
        else:
            start_port = int(start_port)

        end_port = console.input("[bold yellow]Enter ending port (default 1024): [/bold yellow]")
        if not end_port:
            end_port = 1024
        else:
            end_port = int(end_port)

        if start_port > end_port:
            console.print("[bold red]❌ Starting port cannot be greater than ending port.[/bold red]")
            sys.exit()
        
        return start_port, end_port

    except ValueError:
        console.print("[bold red]❌ Invalid port number.[/bold red]")
        sys.exit()

def scan_ports(target, start_port, end_port):
    console.print("\n[bold blue]Starting Scan...[/bold blue]")
    console.print(f"Target: [cyan]{target}[/cyan]")
    console.print(f"Ports: [cyan]{start_port}[/cyan] to [cyan]{end_port}[/cyan]")
    console.print(f"Time started: [dim]{str(datetime.now())}[/dim]\n")

    open_ports = []
    
    total_ports = end_port - start_port + 1

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console
    ) as progress:
        task = progress.add_task("[cyan]Scanning ports...", total=total_ports)
        
        try:
            for port in range(start_port, end_port + 1):
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                socket.setdefaulttimeout(0.1) # Further reduced timeout for responsiveness
                
                result = s.connect_ex((target, port))
                if result == 0:
                    open_ports.append(port)
                    # console.print(f"[green]✔ Port {port} is OPEN[/green]") # Optional immediate feedback
                s.close()
                progress.advance(task)
                
        except KeyboardInterrupt:
            console.print("\n[bold red]⚠ Scan interrupted by user.[/bold red]")
            sys.exit()
        except socket.error:
            console.print("\n[bold red]❌ Could not connect to server.[/bold red]")
            sys.exit()

    return open_ports

def display_results(open_ports):
    console.print("\n")
    if not open_ports:
        console.print("[yellow]No open ports found.[/yellow]")
    else:
        table = Table(title="Scan Results", show_header=True, header_style="bold magenta")
        table.add_column("Port", style="cyan", justify="center")
        table.add_column("Status", style="green", justify="center")
        
        for port in open_ports:
            table.add_row(str(port), "OPEN")
        
        console.print(table)

    console.print("\n[bold blue]Scanning completed[/bold blue]")
    console.print(f"Time finished: [dim]{str(datetime.now())}[/dim]")

def main():
    print_banner()
    target = get_target()
    start_port, end_port = get_ports()
    
    open_ports = scan_ports(target, start_port, end_port)
    display_results(open_ports)

if __name__ == "__main__":
    main()
