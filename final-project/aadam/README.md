## Independent Artist Success in the United States

### Research Question

How difficult is it to have a successful hit song on the Billboard Hot 100 as an artist signed to an independent label.

### Dataset

For my dataset, I looked at 3 different weeks across 3 different years of Hot 100 song data to get a clear picture of what songs are popular. I then converted them into a dataset with the variables of artist name, song name and label the artist is signed to and the song is released under.

### Dataset Sources and Provenance

To acquire the data, I was able to look at the official Billboard website. However, previous chart weeks are locked behind a paywall so I had to resort to archive website. I downloaded the data from one website as a CSV file and audited it using another archive website.

Sources:
 - ChartsDatabase: chartsdatabase.me
 - Music Charts Archive: musicchartsarchive.com

### Method

I combined all 3 weeks of chart data into a single spreadsheet, then uploaded the data into a Jupyter notebook where I was able to transform and analyze it. The first thing I did was simply count up how many songs were released under each label. Then, I simply combined all the non-major label entries into one, which totaled 32 songs. Next, for each label (Universal, Sony, Warner and Independent), I calculated the mean and median rank, total points based off adding up all total song positions (a #1 counts as 100, #2 as 99 etc.), as well as the share of entries and points as percentages. To close out the numerical analysis, I wanted to calculate the breakdown of unique artists by label.
For the data visualization, I started by generating a bar chart of the label breakdown for all 3 weeks across the 3 years. I then created a boxplot and scatter plot of rank by label (with an inverted y-axis so #1 is at the top) to show whether independent tracks cluster lower on the chart or compete evenly in the Top 10. Finally, I created a grouped bar chart of top 10 vs. full Hot 100 to compare each major label's share of the Top 10 against its share of the full 100 to highlight top of chart concentration. 

### Limitations and Findings

The main issue with this project is that the scope is limited. My data takes place over the span of 3 years, which is not a significant amount of time. While I do think my sample accurately reflects the current breakdown of label dominance against independent artists, a longer timeline of data could give a better idea of how the breakdown has changed over time. I originally wanted to break the independent artist category down by label, but since each one only had 1-3 songs, with the majority having only 1, this seemed unnecessary. Another minor issue is that I was unable to verify which label a couple of the independent artists belong to, however this was inconsequential as I ended up grouping all independent artists into one category.
As I expected, the vast majority of songs were released under the 3 major labels. Universal has the most by far with 136 songs, with Sony having 77 and Warner having 55. A couple independent labels managed to have 2 or 3 such as Double P and UnitedMasters, however the majority of independent labels only managed to get 1 song on the charts for the 3 weeks I analyzed. I didn’t notice a significant shift in the breakdown of label percentage betweeb years. The most noticeable change was Universal Music Group jumping from 41% to 54% from 2024 to 2025, before going back down to 41% in 2026. This is as to be expected, as not much is likely to change in the span of 3 years. Universal is about twice as big as Sony and Warner in terms of chart success, with them having 45.3% of the entries versus Sony and Warner having 25.7% and 18.3% respectively. All independent labels together only make up 10.7% of the songs on the charts. Universal has 37.7% of all the artists across the 3 weeks, Sony and Warner having 27.3% and 20.1% respectively, and independent artists having 14.9% of the Hot 100.
The range of independent songs is much smaller and lower on the charts than the major labels as expected. The independent songs are also almost exclusively clustered at the bottom, except for a couple outliers at the top. Universal Music Group is the only label to have its percentage of songs in the top 10 be higher than its overall percentage of the top 100, showing that not only does it take up the majority of the overall charts, it also takes up 70% of the top 10 as well. Meanwhile Sony and Warner only take up 16.7% and 10% respectively, whereas independent labels only make up 3.3%.


### Data Access and Reuse

The raw datasets will not be uploaded to Github because of their size but can be accessed through the links in the dataset sources section.

- Rotten Tomatoes ratings(CC BY 4.0)- can be reused, modified, and shared as long as credit is given to the original source and any changes made are mentioned.
- Letterboxd ratings(CC BY-NC-SA 4.0)-can be reused and modified for non commercial purposes with credit to the original source. Modified versions that are shared must follow the same license.
- Rotten Tomatoes critic reviews(CC0 1.0) - the dataset is available for reuse, but the actual written reviews may still be copyrighted by the original authors.

The movie_reception_final.csv file contains the ratings, calculated values, and annotations from my project. I removed the actual review text from this file and kept the review URLs instead.

The final dataset can be reused for non commercial purposes under CC BY-NC-SA 4.0, with credit to this project and the original datasets. The annotations, code, and documentation are also available for reuse under their applicable licenses.

License information:
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

### Reproduction Instructions

To reproduce the dataset and audit -

1. Find the datasets from either of the linked websites, download as a CSV if possible or create them yourself.
2. Put the files in the data folder
4. Install required python libraries.
5. Run the following commands from the aadam folder:

  import pandas as pd
  import matplotlib.pyplot as plt
  import seaborn as sns

6. Open notebooks/audit.ipynb and run all the cells with aadam as the working directory to reproduce the audit and visuals.
