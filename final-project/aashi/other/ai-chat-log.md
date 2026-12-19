## AI chat log

I used ChatGPT throughout this project for coding assistance, debugging, documentation, analysis, and formatting.

### Coding and debugging

- I used AI to help me learn what pandas code to use for cleaning and merging the datasets. It explained how to calculate average Letterboxd ratings, count ratings per movie, clean movie titles, and merge datasets based on the cleaned titles.
- AI helped me write and debug parts of the scripts for selecting critic reviews and merging ratings, reviews, and my annotations into the final dataset.
- While working on my audit notebook, I asked AI to explain some functions and syntax I had not used before:
  - `sort_values()` - sorting records based on a particular column.
  - `pd.crosstab()` - looking at the relationship between categories and their frequencies.
  - `.loc[]` - accessing specific rows and columns or updating values based on conditions.
  - `plt.xticks()` - changing the appearance and rotation of x-axis labels.
- I also asked AI to explain `import os`, `os.chdir("..")`, relative file paths, and notebook working directories after running into a FileNotFoundError. I wanted a solution that would work even if I ran the notebook cells multiple times.
- I ran the code and looked at the outputs while working through the analysis.

### Data audit and analysis

- AI helped me write code to examine missing values, duplicates, dataset coverage, filtering counts, rating distributions, correlations, movie rankings, and annotation categories.
- I used AI to help identify relevant patterns in the outputs (supplementing my own analysis) and understand how my filtering decisions could have affected the final sample.
- AI also helped me check numerical results to verify I was doing it right.

### Review annotations

- My original review categories and observations were based on my interpretation of the critic reviews.
- After receiving instructor feedback, I used AI to suggest more specific subject topics, secondary themes, and high, medium, or low confidence levels based on my existing annotations.
- AI helped me with the `update_annotations.py` script to add these fields to my annotations. I manually reviewed the suggestions.
- AI also helped me explain the annotation framework, including what the confidence levels meant and how reviews with multiple possible categories could be represented.

### Documentation and data essay

- I used AI to help organize parts of my README, including the data dictionary, dataset provenance, annotation framework, limitations, reproduction instructions, and reuse conditions.
- AI helped me format my references.
- I used AI to help revise sections of my data essay - to make sure it was clear to an independent source and I had enough detail. I did not accept every suggested change.
- I also used AI to identify ways to reduce the word count. I rejected some suggestions that I felt removed important parts of the story and instead shortened individual sentences and paragraphs.
- AI helped me compare my final essay and code against the assignment requirements and feedback from Milestone 2.

### QMD formatting

- I used AI to convert my final written essay into the required `.qmd` format using the template provided by the instructor.
- I specifically asked AI to preserve my original writing rather than rewrite it during the conversion.
- AI formatted the YAML header, headings, subheadings, references, and relative links to my dataset, notebook, code, and README.
- I used AI to learn how to preview the essay using Quarto, and I rendered it locally to check the final output.

### AI disclosure

I also used ChatGPT to summarize my previous AI usage and help draft this chat log. Throughout the project I asked AI to explain unfamiliar concepts and code rather than just provide solutions, and I reviewed, tested, edited, or rejected its suggestions while working on the project.