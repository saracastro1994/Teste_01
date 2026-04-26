from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

console = Console()

def exibir_menu():
    table = Table(title="Calculadora Antigravity - By Sara Castro", show_header=True, header_style="bold magenta")
    table.add_column("Opção", style="cyan", justify="center")
    table.add_column("Operação", style="white")
    
    table.add_row("1", "Soma (+)")
    table.add_row("2", "Subtração (-)")
    table.add_row("3", "Multiplicação (*)")
    table.add_row("4", "Divisão (/)")
    table.add_row("0", "Sair")
    
    console.print(table)

def calcular():
    while True:
        console.clear()
        console.print(Panel("[bold blue]Calculadora Python Premium[/bold blue]", expand=False))
        exibir_menu()
        
        escolha = Prompt.ask("Escolha uma opção", choices=["1", "2", "3", "4", "0"])
        
        if escolha == "0":
            console.print("[yellow]Até logo![/yellow]")
            break
            
        try:
            num1 = float(Prompt.ask("Digite o primeiro número"))
            num2 = float(Prompt.ask("Digite o segundo número"))
            
            resultado = 0
            operacao = ""
            
            if escolha == "1":
                resultado = num1 + num2
                operacao = f"{num1} + {num2}"
            elif escolha == "2":
                resultado = num1 - num2
                operacao = f"{num1} - {num2}"
            elif escolha == "3":
                resultado = num1 * num2
                operacao = f"{num1} * {num2}"
            elif escolha == "4":
                if num2 == 0:
                    console.print("[bold red]Erro: Divisão por zero não permitida![/bold red]")
                    Prompt.ask("\nPressione Enter para continuar")
                    continue
                resultado = num1 / num2
                operacao = f"{num1} / {num2}"
            
            console.print(Panel(f"[bold green]Resultado de {operacao}:[/bold green]\n[bold white]{resultado}[/bold white]", 
                               title="Sucesso", border_style="green", expand=False))
            
        except ValueError:
            console.print("[bold red]Erro: Por favor, digite apenas números![/bold red]")
            
        Prompt.ask("\nPressione Enter para continuar")

if __name__ == "__main__":
    calcular()
