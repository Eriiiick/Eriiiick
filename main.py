#!/usr/bin/env python3
"""
AI Job Search Tool - Your AI-powered career assistant
Find jobs, freelance work, or start your own business
"""
import asyncio
import sys
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown
from rich import print as rprint
from dotenv import load_dotenv

from src.job_searcher import JobSearcher
from src.freelance_finder import FreelanceFinder
from src.ai_assistant import AIAssistant
from src.startup_ideas import StartupIdeaGenerator

# Load environment variables
load_dotenv()

app = typer.Typer(help="AI Job Search Tool - Find your next opportunity!")
console = Console()


@app.command()
def search_jobs(
    keywords: str = typer.Option("AI,machine learning,python", help="Comma-separated keywords"),
    remote_only: bool = typer.Option(True, help="Show only remote jobs"),
    limit: int = typer.Option(20, help="Maximum number of results")
):
    """Search for AI and tech jobs across multiple platforms"""
    console.print("\n[bold cyan]🔍 Searching for jobs...[/bold cyan]\n")

    keyword_list = [k.strip() for k in keywords.split(',')]
    searcher = JobSearcher()

    # Run async search
    jobs = asyncio.run(searcher.search_all(keyword_list))

    if not jobs:
        console.print("[yellow]No jobs found. Try different keywords![/yellow]")
        return

    # Limit results
    jobs = jobs[:limit]

    # Display results
    for i, job in enumerate(jobs, 1):
        table = Table(title=f"[bold]{i}. {job.get('title', 'N/A')}[/bold]",
                     show_header=False, border_style="cyan")

        table.add_row("[bold]Company[/bold]", job.get('company', 'N/A'))
        table.add_row("[bold]Location[/bold]", job.get('location', 'N/A'))
        table.add_row("[bold]Source[/bold]", job.get('source', 'N/A'))
        table.add_row("[bold]Posted[/bold]", str(job.get('posted', 'N/A')))

        if job.get('salary'):
            table.add_row("[bold]Salary[/bold]", str(job['salary']))

        if job.get('tags'):
            tags = ', '.join(job['tags'][:5]) if isinstance(job['tags'], list) else str(job['tags'])
            table.add_row("[bold]Tags[/bold]", tags)

        table.add_row("[bold]URL[/bold]", job.get('url', 'N/A'))

        if job.get('description'):
            desc = job['description'][:200] + "..." if len(job['description']) > 200 else job['description']
            table.add_row("[bold]Description[/bold]", desc)

        console.print(table)
        console.print()

    console.print(f"[bold green]✓ Found {len(jobs)} opportunities![/bold green]\n")


@app.command()
def freelance():
    """Get freelance opportunities and strategies"""
    console.print("\n[bold cyan]💼 Freelance Opportunities & Strategies[/bold cyan]\n")

    finder = FreelanceFinder()

    # Show AI service ideas
    console.print("[bold yellow]🚀 AI Freelance Service Ideas:[/bold yellow]\n")
    ideas = finder.get_ai_freelance_ideas()

    for i, idea in enumerate(ideas[:5], 1):  # Show top 5
        panel = Panel(
            f"[bold]{idea['service']}[/bold]\n\n"
            f"{idea['description']}\n\n"
            f"💰 Rate: {idea['potential_rate']}\n"
            f"📊 Difficulty: {idea['difficulty']}\n"
            f"🎯 Demand: {idea['market_demand']}\n"
            f"🛠️  Skills: {', '.join(idea['skills_needed'])}\n"
            f"📱 Platforms: {', '.join(idea['platforms'])}",
            border_style="green",
            title=f"Idea #{i}"
        )
        console.print(panel)

    console.print(f"\n[dim]Showing 5 of {len(ideas)} ideas. Run with --all flag to see more.[/dim]\n")

    # Show platform strategies
    console.print("\n[bold yellow]🎯 Platform Strategies:[/bold yellow]\n")
    strategies = finder.get_platform_strategies()

    for platform, info in list(strategies.items())[:3]:
        console.print(f"[bold cyan]{platform}[/bold cyan]")
        console.print(f"  Strategy: {info['strategy']}")
        console.print(f"  Best for: {info['best_for']}\n")

    # Show quick start plan
    console.print("\n[bold yellow]📅 4-Week Quick Start Plan:[/bold yellow]\n")
    plan = finder.get_quick_start_plan()

    for phase, tasks in plan.items():
        console.print(f"[bold green]{phase}[/bold green]")
        for task in tasks[:3]:  # Show first 3 tasks
            console.print(f"  • {task}")
        console.print()


@app.command()
def startup(
    validate: Optional[str] = typer.Option(None, help="Validate your startup idea"),
    show_ideas: bool = typer.Option(False, "--ideas", help="Show startup ideas")
):
    """Explore startup ideas or validate your own"""
    generator = StartupIdeaGenerator()

    if validate:
        console.print(f"\n[bold cyan]🔍 Validating idea: {validate}[/bold cyan]\n")
        result = generator.validate_idea(validate)

        if 'analysis' in result:
            md = Markdown(result['analysis'])
            console.print(Panel(md, border_style="cyan", title="Idea Analysis"))
        else:
            console.print(result['framework'])

        console.print("\n[bold yellow]📋 Validation Checklist:[/bold yellow]")
        for item in generator.get_validation_checklist():
            console.print(f"  {item}")

    elif show_ideas:
        console.print("\n[bold cyan]💡 Micro-SaaS Startup Ideas[/bold cyan]\n")
        ideas = generator.get_micro_saas_ideas()

        for i, idea in enumerate(ideas, 1):
            console.print(f"\n[bold green]#{i} {idea['name']}[/bold green]")
            console.print(f"[dim]{idea['description']}[/dim]\n")
            console.print(f"⏱️  Time to build: {idea['time_to_build']}")
            console.print(f"💰 Revenue potential: {idea['revenue_potential']}")
            console.print(f"📊 Competition: {idea['competition']}")
            console.print(f"🎯 Differentiation: {idea['differentiation']}\n")
            console.print("[bold]MVP Steps:[/bold]")
            for step in idea['mvp_steps']:
                console.print(f"  {step}")
            console.print("\n" + "="*80)

        console.print("\n[bold yellow]🎯 Indie Hacker Tips:[/bold yellow]")
        for tip in generator.get_indie_hacker_tips()[:8]:
            console.print(f"  • {tip}")
    else:
        console.print("\n[yellow]Use --ideas to see startup ideas or --validate to validate yours[/yellow]")
        console.print("[dim]Example: python main.py startup --validate \"AI tool for lawyers\"[/dim]\n")


@app.command()
def cover_letter(
    job_title: str = typer.Option(..., prompt="Job title"),
    company: str = typer.Option(..., prompt="Company name"),
    job_description: str = typer.Option("", prompt="Job description (or press Enter to skip)"),
    your_experience: str = typer.Option("", prompt="Your relevant experience (or press Enter to skip)"),
):
    """Generate an AI-powered cover letter"""
    console.print("\n[bold cyan]✍️  Generating cover letter...[/bold cyan]\n")

    assistant = AIAssistant()

    if not assistant.validate_api_key():
        console.print("[yellow]⚠️  No API key found. Using template mode.[/yellow]")
        console.print("[dim]Set ANTHROPIC_API_KEY in .env for AI-powered generation.[/dim]\n")

    letter = assistant.generate_cover_letter(
        job_title=job_title,
        company=company,
        job_description=job_description or "Not provided",
        your_experience=your_experience or "General software development experience"
    )

    panel = Panel(letter, border_style="green", title=f"Cover Letter for {job_title} at {company}")
    console.print(panel)

    # Offer to save
    save = typer.confirm("\nSave to file?")
    if save:
        filename = f"cover_letter_{company.replace(' ', '_').lower()}.txt"
        with open(filename, 'w') as f:
            f.write(letter)
        console.print(f"\n[green]✓ Saved to {filename}[/green]\n")


@app.command()
def proposal(
    project: str = typer.Option(..., prompt="Project description"),
    skills: str = typer.Option("", prompt="Your relevant skills"),
    rate: str = typer.Option("$50/hour", prompt="Your rate"),
):
    """Generate a freelance proposal"""
    console.print("\n[bold cyan]✍️  Generating proposal...[/bold cyan]\n")

    assistant = AIAssistant()

    if not assistant.validate_api_key():
        console.print("[yellow]⚠️  No API key found. Using template mode.[/yellow]")
        console.print("[dim]Set ANTHROPIC_API_KEY in .env for AI-powered generation.[/dim]\n")

    proposal_text = assistant.generate_freelance_proposal(
        project_description=project,
        your_skills=skills or "AI development, Python, full-stack",
        rate=rate
    )

    panel = Panel(proposal_text, border_style="green", title="Freelance Proposal")
    console.print(panel)

    # Offer to save
    save = typer.confirm("\nSave to file?")
    if save:
        filename = "proposal_" + project[:30].replace(' ', '_').lower() + ".txt"
        with open(filename, 'w') as f:
            f.write(proposal_text)
        console.print(f"\n[green]✓ Saved to {filename}[/green]\n")


@app.command()
def linkedin(
    topic: str = typer.Option(..., prompt="Post topic (e.g., 'AI trends', 'my coding journey')"),
):
    """Generate a LinkedIn post to build your brand"""
    console.print("\n[bold cyan]✍️  Generating LinkedIn post...[/bold cyan]\n")

    assistant = AIAssistant()

    if not assistant.validate_api_key():
        console.print("[red]❌ API key required for this feature.[/red]")
        console.print("[dim]Set ANTHROPIC_API_KEY in .env file.[/dim]\n")
        return

    post = assistant.generate_linkedin_post(topic)

    panel = Panel(post, border_style="blue", title=f"LinkedIn Post: {topic}")
    console.print(panel)


@app.command()
def guide():
    """Show a comprehensive getting started guide"""
    guide_text = """
# 🚀 AI Job Search Tool - Complete Guide

## Quick Start Paths

### Path 1: Find a Job
```bash
python main.py search-jobs --keywords "AI,Python,Remote"
python main.py cover-letter
```

### Path 2: Start Freelancing
```bash
python main.py freelance
python main.py proposal
```

### Path 3: Build a Startup
```bash
python main.py startup --ideas
python main.py startup --validate "your idea here"
```

## Commands

- `search-jobs` - Find AI/ML jobs from multiple sources
- `freelance` - Get freelance strategies and opportunities
- `startup` - Explore startup ideas or validate yours
- `cover-letter` - Generate tailored cover letters
- `proposal` - Generate freelance proposals
- `linkedin` - Generate LinkedIn posts
- `guide` - Show this guide

## Setup (Optional)

For AI-powered features, add to `.env`:
```
ANTHROPIC_API_KEY=your_key_here
```

## Next Steps

1. **Job Hunting**: Run search daily, apply to 10-20 jobs/week
2. **Freelancing**: Set up profiles on Upwork/Fiverr, apply to projects
3. **Startup**: Validate idea → Build MVP → Launch → Iterate

## Resources

- Upwork: https://www.upwork.com
- Indie Hackers: https://www.indiehackers.com
- RemoteOK: https://remoteok.com
- Hacker News Jobs: https://news.ycombinator.com/jobs

Remember: Action > Perfection. Start today! 🚀
"""

    md = Markdown(guide_text)
    console.print(Panel(md, border_style="cyan", title="Getting Started Guide"))


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """AI Job Search Tool - Find jobs, freelance work, or start a business"""
    if ctx.invoked_subcommand is None:
        console.print("\n[bold cyan]🤖 AI Job Search Tool[/bold cyan]\n")
        console.print("Find your next opportunity: jobs, freelance, or startup\n")
        console.print("[bold]Quick Commands:[/bold]")
        console.print("  • [green]python main.py search-jobs[/green] - Find AI jobs")
        console.print("  • [green]python main.py freelance[/green] - Freelance strategies")
        console.print("  • [green]python main.py startup --ideas[/green] - Startup ideas")
        console.print("  • [green]python main.py guide[/green] - Full guide\n")
        console.print("[dim]Run 'python main.py --help' for all commands[/dim]\n")


if __name__ == "__main__":
    app()
