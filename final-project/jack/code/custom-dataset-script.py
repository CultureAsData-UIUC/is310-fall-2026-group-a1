# important libraries!
import json
from pathlib import Path
from rich.console import Console
from rich.table import Table

console = Console()
output_file = Path("data/custom-dataset.json")
audio_dramas = []


# defines how the table should display data in the terminal!
def display_audio_dramas(audio_drama_records):
    table = Table(title="Audio Drama Records")
    table.add_column("Title", style="cyan")
    table.add_column("Creator", style="yellow")
    table.add_column("Release", style="magenta")
    table.add_column("Concluded", style="cyan")
    table.add_column("Site Tag(s)", style="yellow")
    table.add_column("Identified Genre(s)", style="magenta")
    table.add_column("Rating", style="cyan")
    table.add_column("Number of Ratings", style="yellow")
    table.add_column("Notes", style="magenta")
    
    # adds audio dramas to the above table
    for audio_drama in audio_drama_records:
        table.add_row(
            audio_drama["title"],
            audio_drama["creator"],
            str(audio_drama["release"]),
            audio_drama["concluded"],
            audio_drama["site-tags"],
            audio_drama["found-genres"],
            audio_drama["rating"],
            audio_drama["rating-quant"],
            audio_drama["notes"],
        )

    console.print(table)


# defines the prompts that lets the user add data :)
def collect_audio_drama():

    title = console.input("[bold]Audio drama title:[/bold] ").strip()
    creator = console.input("[bold]Creator:[/bold] ").strip()
    release = console.input("[bold]Release year:[/bold] ").strip()
    concluded = console.input("[bold]Year concluded/ongoing:[/bold] ").strip()
    sitetags = console.input("[bold]Site tags:[/bold] ").strip()
    foundgenres = console.input("[bold]Identified genres:[/bold] ").strip()
    rating = console.input("[bold]Rating:[/bold] ").strip()
    ratingquant = console.input("[bold]Number of ratings:[/bold] ").strip()
    notes = console.input("[bold]Additional notes:[/bold] ").strip()

    audio_drama = {
        "title": title,
        "creator": creator,
        "release": release,
        "concluded": concluded,
        "site-tags": sitetags,
        "found-genres": foundgenres,
        "rating": rating,
        "rating-quant": ratingquant,
        "notes": notes,
    }

    return audio_drama


# lets the user confirm or deny if they entered their data correctly
def review_audio_drama(audio_drama):
    console.print("\n[bold yellow]Please review your entry:[/bold yellow]")
    display_audio_dramas([audio_drama])
    confirmation = console.input("Is this correct? Enter yes or no: ").strip().lower()
    return confirmation in ["yes", "y"]


# shows the user what the empty table looks like
console.print("[bold yellow]This is how your data will be formatted![/bold yellow]")
display_audio_dramas(audio_dramas)


# lets the user add one audio drama
for entry_number in range(1):
    console.print(f"\n[bold yellow]Adding audio drama info[/bold yellow]")
    new_audio_drama = collect_audio_drama()
    confirmed = review_audio_drama(new_audio_drama)

    # lets the user try again if the first entry was wrong
    if confirmed is False:
        console.print("[yellow]Let's try that again![/yellow]\n")
        new_audio_drama = collect_audio_drama()
        confirmed = review_audio_drama(new_audio_drama)

    # Only add a record to the dataset after the user confirms it.
    if confirmed:
        audio_dramas.append(new_audio_drama)
        console.print("[green]Audio drama added.[/green]")
    else:
        console.print("[red]This audio drama will not be saved.[/red]")

with open("data/custom-dataset.json", "r+") as file:
	audio_dramas = json.load(file)
	audio_dramas.append(new_audio_drama)
	file.seek(0)
	json.dump(audio_dramas, file, indent=4)

console.print("\n[bold green]Your audio drama data has been updated![/bold green]")

console.print(f"File saved at {output_file.resolve()}")

