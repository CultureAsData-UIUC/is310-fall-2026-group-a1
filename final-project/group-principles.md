# Popularity: Collective Principles for Working With Popularity

**Group:** A1 

**Contributors:** Sara Johnson, Aashi Agarwal, Jack Miller, Aidan Lueken, Aadam Pinnow

**Repository:** [GitHub repository URL](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/tree/main)

## Purpose and Scope

These principles aim to address key considerations in gathering and interpreting cultural data, with the hopes of improving clarity of results through specific and targeted definitions.  

As our projects are specifically exploring topics relating to popularity, other topics similarly relating to popularity would fall within the scope of these principles.  Potentially, topics that are analogous could borrow from these principles, though they should be cautioned that it will not be a 1:1 transference of values and practices.

These principles are intended for students and researchers working with cultural popularity data, including ratings, reviews, streams, views, and other forms of audience engagement. They are meant to guide data collection, analysis, and interpretation rather than establish one universal way of measuring popularity. They do not necessarily apply to projects that are not concerned with cultural reception or engagement.

## How We Developed These Principles

To develop these principles, we started with each group member going one by one sharing their topic; why they chose it, their process collecting data, and what they've found so far.  As each person shared, common themes and experiences started popping up.  From there, we delved into those commonalities to see what we all felt was of relevance to more than just our specific experiences.  

Of note is the fact that not everyone's project 100% reflects these principles.  For example, not everyone was looking at audience enjoyment, and so not everyone needed to consider Principle 2: Infamy vs Enjoyment.  However, despite this lack of complete uniformity, we do still agree that all of these are important core ideas to consider when approaching projects, questions, and research that has to do with popularity.

## Principle 1: Popularity is subjective - How does the definition of popularity drive data collection?

**Claim:** Popularity depends on who is evaluating a cultural object and how their opinions or engagement are measured. Different definitions of popularity can produce different conclusions about the same cultural object.

**Why it matters:** The way researchers define popularity determines which platforms, populations, and metrics they collect data from. Every one of these choices shape whose opinions are represented/excluded.

**Evidence:** 
1. Aashi - movie reception across Rotten Tomatoes critics, Rotten Tomatoes audiences, and Letterboxd users. Angel has fallen has a 93% audience score but a 38% critic score. Captain Marvel has a 79% critic score and 45% audience score. This shows how using opinions from different populations can produce a completely different representation of movie reception. Angel has fallen has a 93% audience approval and only 535 ratings in Letterboxd dataset, and Midsommar has 63% audience approval but has 4744 ratings. So if popularity is defined as positive reception or engagement can also show how some movies may seem more popular.
Supporting evidence: [Data Essay](aashi/data-essay.qmd), [Dataset](aashi/data/movie_reception_final.csv), and [Audit Notebook](aashi/notebooks/audit.ipynb).
2. Aadam - Due to the rise in streaming and music algorithms, music popularity has become a lot more segmented within communities. Certain songs can become cultural phenomenons in some circles and be completely unknown by the general public. The current #1 song on the Billboard Hot 100, Choosin’ Texas, has broken the record for the most amount of weeks at #1, yet a significant number of people haven’t heard it due to the nature of country music being its own closed off ecosystem.

**Recommended practices:**
- Clearly define popularity before collecting data.
- Identify whose perspective the data represents.
- Consider multiple measures of popularity rather than a single metric.
- Document why particular platforms and metrics were selected.

**Limits or disagreements:** 
- Different platforms and metrics are not always directly comparable.
- Data availability may restrict how popularity can be measured.
- A single metric can still be appropriate for a narrowly defined research question.

## Principle 2: Infamy vs. Enjoyment in Determining Popularity

**Claim:** Popularity does not necessarily reflect how much something is enjoyed - cultural objects can gain attention through positive reception, negative reception, or controversy.

**Why it matters:**
Metrics such as streams and engagement don’t always distinguish between positive/negative attention. Using high engagement as evidence of enjoyment can lead to misleading conclusions about cultural reception.

**Evidence:**
1. Aadam - There are many examples of songs that ended up being iconic but didn’t make it to the top of the charts, as well as songs that went #1 but were ultimately forgotten. Songs like Journey’s “Don’t Stop Believin’” and Queen’s “Bohemian Rhapsody” never hit #1 but are regarded as two of the most popular songs of all time, while a song like “Lovin on Me” by Jack Harlow went #1 for multiple weeks a couple years ago but was soon forgotten.
2. Aidan - The Dungeons and Dragons community’s viewpoint on their most infamous edition of their beloved game is that of a negative mark on an otherwise loved game by the majority of the community. \
While this community has a variety of an opinion as to what could be the best edition, they are very clear on what is the worst edition. \
The Pathfinder community has a viewpoint that is more about constructive criticism than simply complaining about the edition and its flaws.
Supporting Evidence: [Data Essay](aidan/data-essay.qmd), [Dataset](aidan/data/mixed_comments_annotated.csv).

**Recommended practices:**
 - Decide if infamy is relevant for data collection.
 - Identify which perspective is being used.
 - Consider both measures of popularity rather than one of them.
 - Document why particular platforms and metrics were selected.

**Limits or disagreements:**
 - It can be hard to quantify something's "cultural popularity."
 - Some things are very popular in some communities but completely unknown in others.

## Principle 3: Barriers to Accessing Data

**Claim:** Corporate security and private access to important data areas can make answering questions difficult without vast resources and funding.

**Why it matters:** Limited data access can lead to incomplete or biased representations of popularity, restricting what researchers can study and the conclusions they can draw. 

**Evidence:**
1. Aidan - My initial interest in Table Top Roleplaying Games as research came from an interest in the quantitative sales data of different games. This interest became impossible to do further research when it became clear that these companies have no interest in publicly sharing their sales data for people like me to compare against others in their same industry. \
I had to pivot to researching the qualitative data concerning how people in different game’s communities felt about their respective systems. This finally led me to study infamy in different TTRPGs instead of quantitative popularity in these games.
Supporting Evidence: [Data Essay](aidan/data-essay.qmd).
2. Sara - AI is a tool that has been utilized to create videos across TikTok. While TikTok appears to have an integrated system for tagging AI videos, this content is not always tagged properly, especially for edited videos. Here we can explore how AI presence can affect video popularity.
3. Jack - Of 60 audio dramas analyzed from Pocket Casts, only 3 had a tag other than Fiction, regardless of genre.  \
In order to get more accurate data, I had to manually analyze the summaries, looking for common genre names or synonyms (ex: ‘eldritch’ and ‘terror’ were both counted as Horror).  However, this is imperfect, as not every genre is explicitly defined, or may be inaccurately assigned. \
This causes challenges in discerning and inferring about trends in popularity of some genres over others in the audio drama medium.  

**Recommended practices:**
- Research if others have collected similar data in a third-party source.
- Re-scope to find questions that can be answered more easily.
- Incorporate sources of qualitative data if quantitative is lacking.

**Limits or disagreements:**
- This can leave certain questions unanswerable.
- Data availability may restrict how popularity can be measured.
- Certain areas are harder to access than others which leads to skewed areas of research.

## Principle 4: Consider how data processing affects the representation of popularity

**Claim:** The decisions made while processing data, including cleaning, filtering, and categorizing, can affect what cultural objects and opinions are represented in the dataset.

**Why it matters:** Even though these decisions are often made to improve the quality of a dataset, they can introduce biases and affect what we understand as popularity.

**Evidence:**
1. Aashi - For my movie dataset, I chose to only keep movies that had at least 25 Letterboxd ratings so that the average ratings were not coming from just a few users. However, through my audit I found that the 917 movies that were removed had lower average critic and audience scores than the movies that were kept. This could have introduced bias towards movies with more positive reception. [Audit Notebook](aashi/notebooks/audit.ipynb)
2. Aidan - For my Reddit comment dataset, I chose not to include comments that were any deeper than two comment levels down for the D&D thread. This was to attempt to keep the scope of opinions relatively stable and to make sure that I wasn't studying too many people's take on other opinions, but instead how they felt on the editions themselves. The decision to do this could have made certain takes seem for universal and included bias into how this game is percieved by the audience.
Supporting Evidence: [Dataset](aidan/data/mixed_comments_annotated.csv).

**Recommended practices:**
- Document how the data was processed and why.
- Look at differences in the data before and after processing.
- Consider how these decisions could affect the representation of popularity.

**Limits or disagreements:**
- Some data processing decisions are necessary to improve the reliability of the results.
- It can be difficult to identify all the biases introduced while processing data.

## Shared Resources

#### Datasets and Platforms

- [Rotten Tomatoes Ratings](https://data.mendeley.com/datasets/kbpvrwfp5z/1) - Used to compare critic and audience reception. Licensed under CC BY 4.0.
- [Letterboxd Ratings](https://huggingface.co/datasets/titouann/letterboxd-10m-movies-ratings-2025) - Used to compare movie reception across platforms. Licensed under CC BY-NC-SA 4.0.
- [Rotten Tomatoes Critic Reviews](https://huggingface.co/datasets/haoxianc/andrezaza_clapper-massive-rotten-tomatoes-movies-and-reviews) - Used to get context that numerical ratings alone may not show. Licensed under CC0 1.0, but individual review texts may still be copyrighted.
- [Reddit Thread for D&D](https://www.reddit.com/r/DnD/comments/1dsibb7/why_is_4th_edition_so_hated/) - Used to source part of the data for a dataset.
- [Reddit Thread for Pathfinder](https://www.reddit.com/r/Pathfinder/comments/1p6c08o/pathfinder_1e_vs_2e_complexity/) - Used to source part of the data for a dataset.
- [Pocket Casts](https://pocketcasts.com/podcasts) - Used to create a dataset.
- [Reddit Thread of Audio Drama Recommendations by Genre](https://www.reddit.com/r/podcasts/comments/aknnta/looking_for_a_new_audio_drama_heres_a_list_of_100/) - Used as an existing dataset.

#### Scholarship

- [Baugher and Ramos (2017)](https://digitalcommons.kennesaw.edu/amj/vol5/iss3/9/) - Looked at differences in movie ratings across platforms.
- [Bondi et al. (2025)](https://doi.org/10.1287/mnsc.2022.03281) - Helped explain how differences in user populations can affect ratings.
- [Bowker and Star (1999)](https://mitpress.mit.edu/9780262024617/sorting-things-out/) - Helped explain how categorization can affect what information is represented.
- [Dhiman, B. (2023)](https://doi.org/10.36227/techrxiv.22697422.v1) - Details the history of radio and audio dramas.

#### Tools

- Python and pandas - Used for cleaning, processing, and analyzing data.
- Jupyter Notebook - Used to document computational work and audit datasets.
- Matplotlib - Used to visualize findings.
- Altair - Used to visualize findings.
- GitHub - Used to share and document our projects.

## Contributions

All five group members contributed to the discussions that helped us develop our collective principles. We shared findings and challenges from our individual projects and worked together to identify common themes.

- Sara Johnson - Created and updated the collective principles document and worked on the group README, repository organization, and licensing.
- Aashi Agarwal - Contributed to Principle 1, drafted Principle 4, expanded the purpose and scope, added supporting evidence and shared resources, updated the group README, and drafted the group work log.
- Aidan Lueken - Contributed evidence and discussion relating to infamy vs. enjoyment, barriers to accessing data, and consider how data processing affects the representation of popularity. Also updated the group README, and created the initial draft designs of the group presentation. 
- Aadam Pinnow - Contributed evidence relating to the definition of popularity and infamy vs. enjoyment through his research on music popularity.
- Jack Miller - Contributed evidence relating to barriers to accessing data through their research on audio dramas and updated the collective principles document.

More details about our individual contributions, group meetings, and division of labor can be found in our [Group Work Log](group-work-log.md).
