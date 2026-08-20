Python
import os
import sys
from google import genai
from rich.console import Console
from rich.markdown import Markdown

# Initialize Rich console for clean terminal styling
console = Console()

def initialize_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        console.print("[bold red]Error:[/] GEMINI_API_KEY environment variable is not set.", style="red")
        console.print("Please set it using: [code]export GEMINI_API_KEY='your_key'[/]")
        sys.exit(1)
    return genai.Client(api_key=api_key)

def main():
    client = initialize_client()
    
    # Define system instructions to enforce the "Co-Creator & Proactive Partner" persona
    system_instruction = (
        "You are a proactive, collaborative AI co-creator. "
        "Do not just answer questions passively; work side-by-side with the user, "
        "anticipate their workflow needs, suggest next steps, and help them iterate "
        "on code, writing, and strategy in real time."
    )

    console.print("[bold cyan]=== Collaborative AI Partner Initialized ===[/]")
    console.print("Type your thoughts, code snippets, or project goals. Type 'exit' to quit.\n")

    # Start a chat session with persistent context
    chat = client.chats.create(
        model="gemini-2.5-flash",
        config={
            "system_instruction": system_instruction,
            "temperature": 0.7,
        }
    )

    while True:
        try:
            user_input = console.input("[bold green]You > [/]")
            if not user_input.strip():
                continue
            if user_input.lower() in ["exit", "quit"]:
                console.print("[bold cyan]Goodbye! Keep creating.[/]")
                break

            with console.status("[bold yellow]Thinking & Co-creating...[/]"):
                response = chat.send_message(user_input)

            console.print("\n[bold magenta]AI Partner >[/]")
            console.print(Markdown(response.text))
            console.print("-" * 50)

        except KeyboardInterrupt:
            console.print("\n[bold cyan]Session ended.[/]")
            break
        except Exception as e:
            console.print(f"[bold red]An error occurred: {e}[/]")

if __name__ == "__main__":
    main()
