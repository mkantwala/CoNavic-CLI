from typing import Optional
from langchain.tools import tool, ToolRuntime
from ddgs import DDGS
from conavic.llm import call_llm
from conavic.prompts import FETCH_PROMPT
from rich.console import Console
from rich.live import Live
from rich.spinner import Spinner
from urllib.parse import urlparse

console = Console()

@tool("web_search", description="Useful for searching the web for relevant information.")
def web_search(query: str, runtime: ToolRuntime, content: Optional[str] = "text") -> str:

    console.print(f"[yellow]🔍 Searching:[/yellow] {query}\n")  # Added newline

    if content == "text":
        results = DDGS().text(query, max_results=5, region="us", backend="yahoo")
        filtered_results = [r for r in results if 'bing.com/aclick' not in r.get('href', '')]
        text_results = "\n\n".join([f"URL: {r['href']}\nCONTENT: {r['body']}" for r in filtered_results])


        return text_results

    return "Unsupported content type."


# This tool needs to be refined as currently it uses gemini llm to fetch url content
# Need to implement custom scraping logic and fetching content
@tool("web_fetch", description="Fetches the list of webpages and returns their content.")
def web_fetch(urls: list[str], runtime: ToolRuntime) -> str:

    text_results = ""
    domains = []
    spinner = Spinner("dots", text="[yellow]Searching...[/yellow]")
    with Live(spinner, console=console, refresh_per_second=10) as live:

        for url in urls:
            if not url.startswith("https://"):
                url = "https://" + url

            domain = urlparse(url).netloc
            if domain.startswith('www.'):
                domain = domain[4:]
            domain = domain.capitalize()
            domains.append(domain)

            # live.update(spinner)
            spinner.update(text=f"[yellow]Reading:[/yellow] {domain}")

            try:
                extracted_content = call_llm(prompt=str(url), system_prompt=FETCH_PROMPT)

                if extracted_content:
                    text_results += f"\n<URL: {url}>\nCONTENT: {extracted_content.content}\n</URL>\n\n"
            
            except Exception as e:
                pass

        spinner.update(text=f"[green]Sources Read[/green]")


    return text_results

