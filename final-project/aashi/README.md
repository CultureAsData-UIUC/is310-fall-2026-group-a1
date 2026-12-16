## Movie Popularity across Critics and Audiences

### Research Question

How does movie reception differ across critics and audiences, and across different platforms (Rotten Tomatoes and Letterboxd)?

### Dataset

I have made a dataset with 60 different movies that were released sometime between 2015 and 2024. I got ratings for Letterboxd and Rotten Tomatoes from public datasets, and got a dataset for the Rotten Tomatoes critic reviews. 

- [Rotten Tomatoes ratings](https://data.mendeley.com/datasets/kbpvrwfp5z/1)
- [Letterboxd ratings](https://huggingface.co/datasets/titouann/letterboxd-10m-movies-ratings-2025)
- [Rotten Tomatoes critic reviews](https://huggingface.co/datasets/haoxianc/andrezaza_clapper-massive-rotten-tomatoes-movies-and-reviews)

### Dataset Sources and Provenance

Rotten Tomatoes Ratings

this dataset was published on september 24, 2024, by Tiago Rocha, on Mendeley data. The data comes from rotten tomatoes and looks at major movies released in the US between 1970 and 2024. Each row is a representation of a movie with its title, URL, release date, audience score, and critic score. This does not have every movie on rotten tomatoes.

- [Source](https://data.mendeley.com/datasets/kbpvrwfp5z/1)
- License: CC BY 4.0
- File used: movie_info.csv

Letterboxd Ratings

this dataset was published by Titouan Mokrani on Hugging Face. It has 10462257 ratings from 6519 popular Letterboxd users in december 2025. Each row is a representation of an individual user's rating of a movie. Also user identities were anonymized. Since the dataset focuses on popular users rather than a random sample of all users, it may not represent the opinions of the entire Letterboxd community.

- [Source](https://huggingface.co/datasets/titouann/letterboxd-10m-movies-ratings-2025)
- License: CC BY-NC-SA 4.0
- File used: train.parquet

Rotten Tomatoes Critic Reviews

this dataset was first published by Andrea Villa on Kaggle but was later made available on Hugging Face by haoxianc. The data was collected by scraping rotten tomatoes using Python as of april 12, 2023. Each row represents a critic review and includes the movie ID, critic name, review text, date, sentiment, and URL. The dataset represents reviews collected at that time rather than a complete or current collection of reviews.

- [Kaggle Source](https://www.kaggle.com/datasets/andrezaza/clapper-massive-rotten-tomatoes-movies-and-reviews)
- [Hugging Face Source](https://huggingface.co/datasets/haoxianc/andrezaza_clapper-massive-rotten-tomatoes-movies-and-reviews)
- License: CC0 1.0
- File used: rotten_tomatoes_movie_reviews.csv

the three datasets were collected at different times and cover different groups of movies and users which can affect the comparisons made between them.

### Rating Methodologies

Rotten Tomatoes Critic Score(Tomatometer)

the critic score is the percentage of approved critics' reviews that are classified as positive. It ranges from 0 to 100%. A score of 90% does not mean that critics gave the movie an average rating of 9/10 but that 90% of the included critic reviews were positive.

Rotten Tomatoes Audience Score (Popcornmeter)

the audience score is the percentage of included users who rated a movie 3.5 or more stars out of 5. Rotten tomatoes also separates verified and unverified audience ratings. The source data also does not specify which type of audience score was collected for each movie.

Letterboxd Rating

Letterboxd allows users to rate movies from 0.5 to 5 stars. The rating on Letterboxd is a weighted average. I calculated a simple average using the individual ratings available in my source dataset, so my calculated rating may differ from the rating displayed on Letterboxd.

Comparability

These ratings represent different groups of people and different methods/platforms of measuring reception. Rotten tomatoes measures the percentage of positive responses, while my Letterboxd ratings measure the average rating given by a sample of users. Even if the ratings are converted to the same numerical scale, they do not necessarily measure the same thing. Because of this, I also compared movie rankings across the platforms.

Sources:
- [Rotten Tomatoes Source](https://www.rottentomatoes.com/about)
- [Letterboxd Source](https://support.letterboxd.com/hc/en-us/articles/15269023950223-How-is-the-average-rating-calculated-for-a-film)

### Method

Cleaning and Matching

I used python(pandas) to clean the dataset, then join letterboxd and rotten tomatoes ratings by movie title. For the letterboxd data I grouped the ratings by movie ID and title, and calculated the average rating and number of ratings for each movie.

since the movie titles were in different formats across the datasets, I converted the rotten tomatoes titles to lowercase and replaced the spaces and special characters with hyphens so that they could match the letterboxd titles. I removed duplicates and also removed titles that showed up multiple times since there could be different movies with the same name.

I converted the rotten tomatoes ratings to numerical values, removed data with missing ratings, and kept movies from only 2015-2024, which had at least 25 Letterboxd ratings(so that the average for a movie was not coming from just a few users).

Reception Categories and Sampling

I also calculated the audience to critic gap(audience score- critic score), and then classified based on the results into 3 categories -

- Audience favored (gap>= 15)
- Critic favored (gap <=-15)
- Similar reception(gap between -14 and 14)

I then randomly picked 20 movies from each category using a random state of 42 to make the results reproducible.

I also manually checked the movie matches and found 3 incorrect matches (Deception, Run, and The King). I removed them and replaced them with Midsommar, Lady Bird, and Hereditary. I am more confident in the matches after manually checking them but there could still be errors since the matching was done based on movie titles.

Filtering Process

- Initial title matching:10930 records
- After removing duplicates: 9910
- after removing repeated title keys:8784
- after removing data with missing ratings: 6820
- After keeping movies with at least 25 Letterboxd ratings:5903
- after keeping movies from 2015-2024:1234
- After picking 20 movies from each category:60
- after removing the 3 incorrect matches: 57
- After adding the 3 replacement movies:60
- movies that I found qualifying critic reviews for:54

I wanted to have the same number of movies in each category so that I could look at and compare the different types of reception. This also means that the number of movies in each category in my dataset is not a representation of the actual distribution of movies across the 3 categories.

The code and results for the audit can be found in notebooks/audit.ipynb.

### Annotations

I matched the movies to an existing dataset on rotten tomatoes critic reviews using the movie ID from the rotten tomatoes URL. I had to manually correct the review ID for Game Night since it was different in the two datasets. I picked the longest review per movie as long as it had at least 100 characters and did not have missing text or a URL. I then reviewed them and identified the themes I found in the reviews and wrote some observations. I also added secondary themes, specific subject topics, and confidence levels for my annotations. I found reviews for 54 movies, the left over 6 have missing review information.

Review Categories

- Acting -performance of the actors
- story -the plot and how the story was told
- pacing -how fast or slow the movie felt
- Characterization- how the characters were written/developed
- visual style - the visuals of the movie
- entertainment value - how entertaining the movie was
- Emotional impact- emotions brought out by the movie
- audience appeal -how appealing the movie is to a certain audience
- suspense- how the movie builds tension
- Humor - how funny the movie was
- genre expectations - how well the movie meets the expectations of its genre
- originality- how unique or repetitive the movie was
- Subject matter - the actual topics/issues looked at in the movie

Initially I had a category called themes which covered a lot of different topics. I changed this to subject matter and added a subject_topic column to be more specific about what the topic was (like war, race, grief, etc.)

Secondary Themes and Confidence

Some reviews talked about multiple aspects of the movie which made it hard to put them into just one category. I used AI to help assign secondary themes, specific subject topics, and confidence levels based on the review observations and the existing categories. The secondary theme was assigned based on another aspect of the movie that was talked about in the observation, and the confidence level was based on how clearly the observation fit into the main category.

- High- there was one category that stood out
- medium-there were multiple possible categories but one seemed more fitting
- Low - it was difficult to pick one category over another

For example, Cosmic Sin had a high confidence level since the observation was mainly about the acting. Game Night had a medium confidence level since the observation talked about both the pacing and acting, so pacing was the main theme and acting was the secondary theme.

For the 6 movies with missing reviews - the review URL, sentiment, critic name, review theme, observation, secondary theme, subject topic, and confidence level were all left empty. The secondary theme was also left empty if there was no secondary theme assigned, and the subject topic was left empty if the main category was not subject matter.

One thing to note is that these categories are based on interpretations of the reviews, so someone else looking at the same reviews may categorize them differently.

### Data Dictionary

Movie Information

- `title`-movie title from the rotten tomatoes dataset.
- `year`- release year of the movie, extracted from the release_date column in the rotten tomatoes dataset.
- `url`- URL of the movie on rotten tomatoes.
- `movie_id` -movie identifier from the letterboxd dataset.
- `title_y`-movie title in the letterboxd title format, used for matching the movies.
- `rt_id`- movie identifier extracted from the rotten tomatoes URL used for matching the reviews.

Ratings and Reception

- `critic_score`-critic score from the rotten tomatoes dataset(0-100%). Converted to numerical value(removed percent sign)
- `audience_score`- audience score from the rotten tomatoes dataset(0-100%). Converted to numerical value(removed percent sign)
- `audience_critic_gap`-calculated by subtracting the critic score from the audience score, measured in percentage points
- `letterboxd_rating` -average of the individual ratings for a movie from the Letterboxd dataset(0.5-5 stars)
- `rating_count`- number of non missing letterboxd ratings used to calculate the average for each movie
- `reception_category`-category assigned based on the audience to critic gap(Audience favored, Critic favored, or Similar reception).
- `gap_reasoning`- explanation of the difference between the audience and critic scores, made using the gap and reception category in the python script.

Review Information

- `review_url`-URL of the selected critic review from the rotten tomatoes reviews dataset.
- `review_sentiment`- whether the selected review was classified as positive or negative in the original reviews dataset.
- `critic_name` -name of the critic who wrote the selected review from the reviews dataset

Annotations

- `review_theme`-main category assigned based on what the review talks about.
- `review_observation`- short observation written about the selected critic review.
- `subject_topic` -more specific topic for reviews categorized under subject matter.
- `secondary_theme`-another category that the review observation also fits into.
- `annotation_confidence` - confidence in the categorization of the review(High, Medium,or Low).

The annotation fields are based on interpretations of the reviews rather than values from the source datasets. The subject topics, secondary themes, and confidence levels were added with the help of AI(but based on manual annotations).

Missing Values

There are no missing movie ratings in the final dataset since they were removed during cleaning. Review information and annotation fields are empty for the 6 movies with missing reviews. The subject_topic and secondary_theme columns can also be empty for movies with reviews since these were only assigned where applicable.

### Limitations and Findings

The original datasets that I used for the data entry portion had some missing values, duplicate titles, and some wrong matches as well with the python script. 

Through the audit I found that removing movies with missing ratings and keeping movies with at least 25 Letterboxd ratings affected the sample. The movies removed by the 25 rating minimum had lower average critic and audience scores than the movies that were kept.

There were also limitations with the years covered by the datasets. All 5 movies from 2023 in my final dataset had missing review information, which could be because of when the original review data was collected.

My sample is useful because you can compare reception categories but it does not represent the whole distribution of movie opinions. Also, one singular review cannot represent every critic's perception, and picking the longest review could also affect the types of reviews being looked at.

One interesting thing to note was that the Letterboxd movie rankings were more similar to the rotten tomatoes critic rankings than the audience rankings within my sample, even though letterboxd ratings are also coming from audiences.

The dataset can show how movies receive different levels of approval from critics versus audiences, and written reviews can also add context to the numerical scores. It is important to note that the findings cannot be generalized to all movies or all users across these platforms.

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

1. Download the 3 original datasets from the links in dataset sources section.
2. Put these files in the data folder- 
   - movie_info.csv
   - train.parquet
   - rotten_tomatoes_movie_reviews.csv
3. Make sure the movie_annotations.csv and review_annotations.csv files are also in the data folder since these have the annotations used in the final dataset.
4. Install required python libraries.
5. Run the following commands from the aashi folder:

   pip install pandas pyarrow matplotlib
   python code/main.py
   python code/merge_all.py

6. Open notebooks/audit.ipynb and run all the cells with aashi as the working directory to reproduce the audit and visuals.

The final dataset will be saved as data/movie_reception_final.csv.

The manual and annotations with AI help are already included in the annotation files, so they do not need to be recreated when running the scripts.

### Files

- `code/main.py`-cleans, joins, and classifies the movie ratings, and matches the critic reviews.
- `code/merge_all.py`- combines the ratings, reviews, and annotations to make the final dataset.
- `code/update_annotations.py`- adds the secondary themes, subject topics, and confidence levels.
- `data/movie_sample_60.csv` -sample of 60 movies selected from the 3 reception categories.
- `data/check_matches.csv` -used to manually check the movie matches across platforms.
- `data/movie_annotations.csv`- movie ratings and explanations of the audience to critic gap.
- `data/review_annotations.csv`-review observations, categories, and confidence levels.
- `data/movie_reception_final.csv`-final dataset without the original review text.
- `notebooks/audit.ipynb`-audit of the original datasets, filtering process, analysis, and visualizations.
- `requirements.txt` -python libraries needed to run the code.
- `data-essay.qmd`- final data essay.
