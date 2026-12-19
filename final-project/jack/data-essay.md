---
title: "Genre Trends Across Audio Dramas"
author: "Jacket Yellowkind" 
date: "2026-12-18" 
group: "A1" 
---


## Introduction

The cultural topic that I chose to explore is audio dramas.  Audio dramas, as the name suggests, are an audio-only storytelling medium featuring
elements such as voice acting and soundscaping.[^category-note]  The question I'm exploring here is genre popularity - what genre trends may exist across audio dramas?  Additionally, does this trend have an identifiable origin/explanation?

I chose this question because I *really* like audio dramas, and anecdotally, I've noticed some trends while listening.[^category-note2]  This research question both helps to satisfy a personal curiosity, and serves another passion of mine: researching audio dramas.  The audio drama medium is relatively *very* new (having come about in its modern understanding around the late 2000s, though it has roots in early radio (Dhiman, 2023)), and has relatively very little research.[^category-note3]  Whenever possible, I love focusing my research on audio dramas to help supplement this in whatever little ways I can!

For this project, I made one custom dataset, which contains 61 audio dramas, and audited an existing dataset, which contains 109 audio dramas.  Together, they total to 157 unique audio dramas.  Combining the two is helpful both to increase the sample size, and also for providing a more complete understanding (as genre categorization can be somewhat subjective).  

For my purposes, 'popularity' is used to refer to the number of instances a genre occurs.  The more occurrences, the more popular it is, regardless of factors such as audience enjoyment.  


## Creating the Custom Dataset

For my custom dataset, I chose to use a sampling of audio dramas from [Pocket Casts](https://pocketcasts.com/), which is a platform that one can listen to podcasts and audio dramas on.  As I have a large number of audio dramas already saved, I went with that for my sample group.  

Right off the bat, there is the significant limitation that this is a biased dataset.  While I do like to believe that it's not as biased as it could be,[^category-note4] this is still an incredibly important fact to acknowledge in interpreting my results.

My chosen method for gathering data was to manually enter it into a Python script, which automatically formatted it into a `.json` file.  I chose this route for the following reasons: 

- Pocket Casts' [Terms of Use](https://support.pocketcasts.com/knowledge-base/general-terms-of-use/#terms-of-use-general) disallows all webscraping.
- Pocket Casts has poor genre documentation for audio dramas, so a significant amount of manual interpretation was required for meaningful data.
- Something about my computer's setup has an interesting quirk that makes it impossible for me to webscrape.  

The data I chose to gather is as follows:

- Title: The audio drama's title
- Creator: The creator or studio that produced it
- Release: When the audio drama began
- Concluded: When or if the audio drama concluded
- Site tags: The genre tags provided by Pocket Casts
- Found Genres: The genres I identified
- Rating: The audio drama's rating (0-5 stars)
- Rating Quant: The number of ratings the audio drama received
- Notes: Any additional comments I may have had

Many of these I feel are self explanatory, but I additionally included data about years, as I was curious about genre trends over time, and rating data, as I wanted the option to examine that as well (though I didn't end up using it).  

Found Genres was an incredibly interpretive category.  Sometimes, audio dramas would include 1-3 genres in the summary, but oftentimes I had to infer what genres may be present (ex: judging a mention of ghosts to be Supernatural).  I took great care to avoid incorrect assignments as much as possible (ex: avoiding assigning metaphorical ghosts as Supernatural), often supplementing summaries with other people's opinions, audio drama websites, and Wikipedia/Fandom Wikis where relevant, and my own experience listening to the audio drama where possible.  However, regardless of that, it's still an imperfect system, and audio drama genres almost certainly are not represented completely, or accurately.  

The list of genres that I developed and used is as follows: 

- Adventure
- Anthology
- Comedy
- Dark comedy
- Coming-of-age
- Dystopian 
- Eldritch
- Erotica
- Drama
- Family drama
- Fantasy
- Urban fantasy
- Historical fiction
- Horror
- Supernatural
- Musical
- Mystery 
- Noir
- Romance
- Satire
- Science fiction
- Time travel 
- Western

I developed this list by referencing [Readers Digest](https://www.rd.com/article/book-genres/) (Beabout, 2024) and [Wikipedia](https://en.wikipedia.org/wiki/List_of_genres) (List of Genres - Wikipedia, n.d.), then customized it to my purposes through use (trimming off unused genres, and adding new ones where necessary).  

For more details on my custom dataset, check out:

- [The complete dataset](data/custom-dataset.json)
- [All charts](notebooks/custom-dataset-charts.ipynb)
- [The README](README.md)


## Auditing Existing Culture as Data

The existing dataset that I chose to audit was [a 2019 Reddit post](https://www.reddit.com/r/podcasts/comments/aknnta/looking_for_a_new_audio_drama_heres_a_list_of_100/) by [tctippens](https://www.reddit.com/user/tctippens/) recommending a list of 109 different audio dramas (tctippens, 2019).  

My goal in auditing this dataset was to bring it into a format that I can easily process (turning it into a `.json` file).  I did this by using an edited version of my custom dataset's Python script, logging the following data: 

- Title: The audio drama's title
- Broad Category: The general category the audio drama was listed under
- Subcategory: The subcategory the audio drama was listed under
- Genre: Any additional genres I identified
- Summary: A copy of the summary provided in the post

In the Genre category, I also split some categories/subcategories where relevant (ex: adding 'Comedy' and 'Fantasy' for an audio drama listed under the 'Comedic Fantasy' subcategory).  I chose to do this to better target broad genre trends.  For example, the four subcategories listing different subgenres of horror now additionally display in the general Horror genre.  

As this was not my dataset, I did not make any attempt to supplement the supplied genres with my own knowledge of any audio dramas.  While no interpretation can be wholly unbiased, I did my best to leave the dataset's contents alone (besides changing the entire format).  

Part of this attempt to leave the dataset's contents as-is included preserving entries that do not fit the common definition of audio drama.  This included some audiobooks, actual-play TTRPG podcasts, and radio broadcasts.  This does distort the resulting data somewhat, with the largest known distortion being 4 additional entries in the Fantasy category.  

For more details on this existing dataset, check out:

- [The complete dataset](data/existing-dataset.json)
- [All charts](notebooks/existing-dataset-charts.ipynb)
- [The README](README.md)


## What the Datasets Reveal Together

Analysis of the two datasets (removing unique genres for standardization) reveals the following top five genres:

|Custom dataset (total, %) |Existing dataset (total, %)|
|--------------|---------------|
|1. Horror (28, 45.9%)|1. Fantasy (31, 28.4%)|
|2. Mystery (16, 26.2%)|2. Science Fiction (31, 28.4%)|
|3. Science Fiction (16, 26.2%)|3. Horror (26, 23.9%)|
|4. Comedy (12, 19.7%)|4. Mystery (21, 19.3%)|
|5. Fantasy (8, 13.1%)|5. Comedy (18, 16.5%)|

*Further exploration may be done by comparing Chart 3 and Chart 5.*

While the exact rankings aren't completely consistent, and each of these datasets has a relatively small sample size, I do believe that this is a strong start for investigation.  (Additionally, while to my knowledge it would not change the rankings, the existing dataset did have the issue of non-audio drama entries, which does affect the exact numbers.)

With my custom dataset, we can additionally see that there is an anecdotal trend of horror audio dramas being created over time:[^category-note5]

![A chart showing the genre distribution of audio dramas started between 2016 and 2026.](images/genre-by-year.png)

*Chart 2: Genre distribution by audio drama release year*

Nothing certain can be drawn from this data, given the aforementioned small sample size and limitations, but it's an interesting first look into this subject.  


<!-- 
## Limits, Ethics, and Uncertainty

I've been discussing these things throughout the entire data essay as they come up, so to avoid redundancy, I'm removing this section.
-->


## Conclusion

While no questions were definitively answered, this was an interesting initial exploration into audio drama trends.  

Further areas that I believe should be targeted in future research are: 

- Expanding the sample size (this is the priority).
- Examining genre trends over time more deeply.
- Comparing genre trends within audio dramas to genre trends in other mediums (such as books, movies, and TV shows).
- Including audio drama popularities (ex: ratings) to explore which genres are more commonly created vs popularly enjoyed.

However, this is by no means an exhaustive list of where this research could be taken!  

It should also be noted that defining 'popularity' is as tricky as it is important.  Here, I used popularity as a synonym for common - looking at only how many times a genre occurred.  However, popularity could also mean any number of things, such as what genres are most commonly enjoyed by fans.  Future research should take care to define their metrics for popularity.  

So, were any of my theories proven/disproven?  Not at all!  From this data, I can't say for sure if horror truly *is* the most popular audio drama, which means I also can't definitively state if my theory about the medium lending itself well to the genre is the cause for its popularity.  

However, anecdotally, this does present a pretty strong beginning argument that horror, mystery, and sci-fi are all going strong in the audio drama scene.  


## Reproducibility and Reuse

- **Group repository:** [is310-fall-2026-group-a1](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1)
- **Custom dataset:** [custom-dataset.json](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/blob/main/final-project/jack/data/custom-dataset.json)
- **Notebook and code:** [notebooks](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/tree/main/final-project/jack/notebooks), [code](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/tree/main/final-project/jack/code)
- **Documentation:** [README](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/blob/main/final-project/jack/README.md)
- **License and reuse conditions:** CC BY-NC-SA 4.0 - for more on licensing, click [here](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/blob/main/LICENSE.md).
- **Suggested citation:** 
> Yellowkind, J. (2026). Genre Trends Across Audio Dramas [Data set]. https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/tree/main/final-project/jack.


## Works Cited

> Beabout, L. (2024, March 18). Your Ultimate Guide to 40 Popular Book Genres. Reader’s Digest. [https://www.rd.com/article/book-genres/](https://www.rd.com/article/book-genres/)

> Dhiman, B. (2023, April). The Rise and Power of Audio Storytelling in the 21st Century: A Critical
Review. (2023). ResearchGate. [https://doi.org/10.36227/techrxiv.22697422.v1](https://doi.org/10.36227/techrxiv.22697422.v1)

> List of genres—Wikipedia. (n.d.). Wikipedia. Retrieved December 19, 2026, from [https://en.wikipedia.org/wiki/List_of_genres](https://en.wikipedia.org/wiki/List_of_genres)

> tctippens. (2019, January 28). Looking for a new audio drama? Reddit. [https://www.reddit.com/r/podcasts/comments/aknnta/looking_for_a_new_audio_drama_heres_a_list_of_100/](https://www.reddit.com/r/podcasts/comments/aknnta/looking_for_a_new_audio_drama_heres_a_list_of_100/)


## AI use

No AI was used in this project.


[^category-note]: Because audio dramas and podcasts often share the same spaces, audio dramas may interchangeably be called podcasts.  However for the sake of clarity here, I will only be calling them audio dramas.  Just keep this in mind, if you explore the datasets and encounter audio dramas with titles like 'Khora Podcast' or 'The Penumbra Podcast'!

[^category-note2]: The trend relevant to this project is that I've noticed a *lot* of horror audio dramas!  Particularly eldritch horror, which is interesting, because I don't frequently find eldritch horror in other mediums.  My current pet theory is that this is because of the medium supporting a common horror philosophy - the monster is always scary when you don't see it.  The audio drama medium, naturally, lends itself very well to this.  A couple other trends I've noticed is the amount of eye imagery, and interestingly, a *surprising* number of audio dramas that feature archiving or archivists specifically.  

[^category-note3]: This does, unfortunately, mean that I struggled a lot with finding any academic sources concerning both audio dramas *and* their genres.  Lots about the history of audio as a medium, and even some about audio dramas as a queer medium!  Which is very interesting, and I did already write a paper on that!  But unfortunately, not relevant here, as queer is not a genre.  

[^category-note4]: The reason I say this is for a couple of reasons.  I'm in a number of audio drama spaces (both for creators and fans), and I save every single audio drama that I come across.  I do not have a preference for genre, and there is no algorithm involved.  However, this does not completely remove all bias from this sampling - even *if* I were completely non-biased (which I'm not), the people that I interact with likely are, which influences the audio dramas that I find through them.  

[^category-note5]: Something else interesting that this chart illustrates is the uptick in audio dramas being created in 2020.  This is likely (at least partially) due to the pandemic, with audio dramas being one of the more feasible art mediums that can be created long-distance, even for large teams.  

<!-- I really hope that the footnotes don't count towards the paper's word count limit haha ^^' 

Word count without references, figure captions, tables, and code: ~1871
Word count without references, figure captions, tables, code, and footnotes: ~1504-->
