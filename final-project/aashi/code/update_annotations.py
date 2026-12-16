import pandas as pd

df = pd.read_csv("data/review_annotations.csv")

df["subject_topic"] = ""

topics = {
    "A Private War": "War",
    "Free State of Jones": "History and politics",
    "Midsommar": "Grief and mental health",
    "Red Sparrow": "Sexual violence",
    "Same Kind of Different as Me": "Race",
    "Song to Song": "Representation",
    "The Founder": "Capitalism",
    "The LEGO NINJAGO Movie": "Commercialism and imagination",
    "The Peanut Butter Falcon": "Friendship and belonging",
    "Yes Day": "Family relationships"
}

for movie in topics:
    df.loc[df["title"] == movie, "subject_topic"] = topics[movie]

df["secondary_theme"] = ""

secondary = {
    "Angel Has Fallen": "Acting",
    "Black or White": "Subject matter",
    "Body at Brighton Rock": "Subject matter",
    "Bone Tomahawk": "Acting",
    "Causeway": "Acting",
    "Game Night": "Acting",
    "Grimcutty": "Subject matter",
    "Hereditary": "Subject matter",
    "Hunter Hunter": "Subject matter",
    "Jumanji: The Next Level": "Humor",
    "Leave No Trace": "Acting",
    "Ralph Breaks the Internet": "Pacing",
    "Red Sparrow": "Acting",
    "Resident Evil: Welcome to Raccoon City": "Story",
    "Shazam!": "Entertainment value",
    "Terminator Genisys": "Characterization",
    "The Birthday Cake": "Originality",
    "The Founder": "Acting",
    "The Love Witch": "Originality",
    "The Other Side of the Door": "Subject matter",
    "The Princess Switch: Switched Again": "Entertainment value",
    "The Secrets We Keep": "Subject matter",
    "The Sisters Brothers": "Pacing",
    "The Suicide Squad": "Emotional impact",
    "Think Like a Dog": "Story",
    "Timmy Failure: Mistakes Were Made": "Audience appeal",
    "Trolls World Tour": "Entertainment value",
    "Vanquish": "Visual style"
}

for movie in secondary:
    df.loc[df["title"] == movie, "secondary_theme"] = secondary[movie]

df["annotation_confidence"] = ""

df.loc[df["review_theme"].notna(), "annotation_confidence"] = "High"

medium = [
    "Angel Has Fallen",
    "Black or White",
    "Body at Brighton Rock",
    "Bone Tomahawk",
    "Captain Marvel",
    "Causeway",
    "Game Night",
    "Hereditary",
    "Hunter Hunter",
    "Jumanji: The Next Level",
    "Leave No Trace",
    "Mack & Rita",
    "Ralph Breaks the Internet",
    "Resident Evil: Welcome to Raccoon City",
    "Shazam!",
    "Terminator Genisys",
    "The Birthday Cake",
    "The Founder",
    "The Good Dinosaur",
    "The Love Witch",
    "The Other Side of the Door",
    "The Princess Switch: Switched Again",
    "The Secrets We Keep",
    "The Sisters Brothers",
    "The Suicide Squad",
    "Think Like a Dog",
    "Timmy Failure: Mistakes Were Made",
    "Trolls World Tour",
    "Vanquish"
]

low = [
    "Grimcutty",
    "Red Sparrow",
    "The LEGO NINJAGO Movie"
]

for movie in medium:
    df.loc[df["title"] == movie, "annotation_confidence"] = "Medium"

for movie in low:
    df.loc[df["title"] == movie, "annotation_confidence"] = "Low"
    
df.to_csv("data/review_annotations.csv", index=False)