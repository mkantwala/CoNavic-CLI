from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.console import Group
from rich.live import Live
from rich.spinner import Spinner
from rich.markdown import Markdown  
from conavic.agent import Agent
from langchain.messages import HumanMessage
console = Console()

def display_welcome():
    title = "Welcome to CoNavic"
    art = """
 ██████╗ ██████╗ ███╗   ██╗ █████╗ ██╗   ██╗██╗ ██████╗
██╔════╝██╔═══██╗████╗  ██║██╔══██╗██║   ██║██║██╔════╝
██║     ██║   ██║██╔██╗ ██║███████║██║   ██║██║██║     
██║     ██║   ██║██║╚██╗██║██╔══██║╚██╗ ██╔╝██║██║     
╚██████╗╚██████╔╝██║ ╚████║██║  ██║ ╚████╔╝ ██║╚██████╗
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝  ╚═══╝  ╚═╝ ╚═════╝
    """
    tagline = "Your Autonomous search Assistant in your CLI"
    
    title_panel = Align.center(Panel.fit(title, style="white", border_style="blue"))
    art_align = Align.center(art, style="bold cyan")
    tagline_align = Align.center(tagline, style="italic white")
        
    group = Group(title_panel, art_align, tagline_align)
    console.print(Panel(group, expand=True, border_style="cyan"))


if __name__ == "__main__":
    display_welcome()

    agent = Agent(id=1)

    while True:
        user_input = console.input("[bold cyan]Ask Anything to search (or 'quit' to exit): [/bold cyan]")
        
        if user_input.lower() == 'quit':
            break

        response = agent.chat(HumanMessage(user_input))
        sources = []
        for i in response:
            for step, data in i.items():
                pass

        

                if ((step == "model") & (data['messages'][-1].content_blocks[0]["type"] == "tool_call")):

                    tool = data['messages'][-1].content_blocks[0]["name"]
                    if tool == "web_fetch":
                        urls = data['messages'][-1].content_blocks[0]["args"]["urls"]
                        sources.extend(urls)

                elif(step == "model"):
                    console.print(Align.center("[bold green]ANSWER:[/bold green]"))
                    # Normalize brackets to standard Markdown format for proper rendering
                    content = data['messages'][-1].content.replace('【', '[[').replace('】', ']]')
                    console.print(Markdown(content))


        if sources:
            sources_md = "\n".join(f"- {url}" for url in sources)
            console.print(Markdown(f"**Sources:**\n{sources_md}"))
        else:
            console.print(Markdown("**Sources:** None"))


