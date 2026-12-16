# IS 310: Popularity Across Media and Culture

![Popularity](other-stuff/images/coverphoto.jpg)

##### Names: Sara, Aidan, Aashi, Aadam, Jack

## Project Stages:

Here are the stages of this project.

- [Planning Document](/planning-document/planning-doc.md)
- [Initial Dataset & Audit Plan](initial-custom-dataset-and-audit-plan/groupplan.md)
- [Group Presentation](final-project/group-presentation.pdf)
- [Final Project](final-project/group-principles.md)

*other-stuff is other projects from the course of this semester - unrelated to this project*

---

## Collective Principles

Through our individual projects, we developed four principles for working with popularity data:

- **Popularity is subjective:** Different definitions of popularity can affect what data is collected and whose opinions are represented.
- **Infamy vs. enjoyment:** High engagement does not necessarily mean that something is well received.
- **Barriers to accessing data:** Limited access to data can affect how popularity is measured.
- **Data processing:** Decisions made while processing data can affect the representation of popularity.

Read our [Collective Principles](final-project/group-principles.md) for more details, evidence, recommended practices, and limitations.

---

## Project Datasets

### Tiktok Explore Page - Dataset

#### Author: Sara Johnson

#### Dataset Summary 

My project is an investigation into the TikTok explore page. Here are the fields collected from my project. Read more about my process here: [final-project\sara](final-project\sara\data-essay.qmd)

| Text | Raw | Description of Field |
| -------- | -------- | -------- |
| Video  | `video_id`   | Anonymized Id of the video; duplicated videos will share the same anonymized id |
| Description   | `description`   | Description of the video  |
| Created   | `created`   | Time when video was posted to the platform   |
| Video Duration   | `duration_sec`  | Duration in seconds of the video   |
| Views   | `views`   | Number of views at time of collection (see below)   |
| Likes   | `likes`   | Number of likes on the video at time of recording (see below)  |
| Comments   | `comments`   | Number of comments on the video at time of recording (see below)  |
| Shares   | `shares`   | Number of shares on the video at time of recording (see below)   |
| Saves   | `saves`   | Number of saves on the video at time of recording (see below)   |
| Music   | `music`  | Background audio used in the video - listed as original sound if one is not used  |
| Hashtags   | `hashtags`   | List of hashtags attached to the video (which may also be present in the description)  |

Link to file: [Project Dataset](final-project/sara/data/public_4_hand_audited.csv)

---

### Movie Popularity - Dataset

#### Author: Aashi Agarwal

#### Dataset Summary

This dataset has data on 60 movies with Rotten Tomatoes critics and audience scores, Letterboxd ratings, and a calculates gap between audience and critic reviews. Then the movies are classified into audience favored, critic favored, and similar reception, and there are 20 of each. I also added review themes and observartions for 53 movies (7 missing), based on a randomly selected review for the movies, to show things that numerical ratings alone may not show. This helps us compare how critics and audiences respond to movies differently, and across different platforms.

Link to file: [Initial Dataset](initial-custom-dataset-and-audit-plan/aashi/output/movie_reception_final.csv)

---

### Insert title here ---------

#### Author: Aidan Lueken

#### Dataset Summary

This dataset was created by collecting Reddit comments discussing Dungeons & Dragons 4th Edition (D&D 4e) and Pathfinder. The dataset is intended to examine how tabletop roleplaying communities discuss different editions of games, particularly in relation to mechanics, combat, complexity, customization, and the overall player experience.

The current dataset contains **54 comments**, consisting of 31 comments from a D&D 4e discussion and 23 comments from a Pathfinder discussion. Comments were collected from Reddit discussion threads and manually organized into a CSV file.

| Text                 | Raw                    | Description of Field                                                       |
| -------------------- | ---------------------- | -------------------------------------------------------------------------- |
| Index                | `index`                | Sequential index assigned to each row of the dataset                       |
| Comment ID           | `id`                   | Unique identifier assigned to each comment in the dataset                  |
| Subreddit            | `subreddit`            | Reddit community where the discussion originated                           |
| Post ID              | `post_id`              | Identifier of the original Reddit discussion                               |
| Edition Focus        | `edition_focus`        | Tabletop RPG edition or comparison discussed by the comment                |
| Comment Text         | `comment_text`         | Original Reddit comment text collected for analysis                        |
| Sentiment            | `sentiment`            | Coded sentiment of the comment toward the edition or topic being discussed |
| Sentiment Confidence | `sentiment_confidence` | Confidence level assigned to the sentiment annotation                      |
| Themes               | `themes`               | Main topics or themes identified within the comment                        |
| Annotation Note      | `annotation_note`      | Additional notes explaining or contextualizing the annotation              |
| Source URL           | `source_url`           | URL of the Reddit discussion from which the comment was collected          |
| Collection Method    | `collection_method`    | Method used to obtain the comment                                          |
| Reddit Score         | `reddit_score`         | Reddit score associated with the comment, when available                   |
| Reddit Author        | `reddit_author`        | Reddit username associated with the comment, when available                |
| Reddit Timestamp     | `reddit_timestamp`     | Timestamp associated with the comment, when available                      |
| Parent Comment ID    | `parent_comment_id`    | Identifier of the comment that the comment replies to, when available      |
| Sentiment Annotator  | `sentiment_annotator`  | Person or process responsible for assigning sentiment                      |

Link to file: [Initial Dataset](initial-custom-dataset-and-audit-plan/aidan)

---

## License

This dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[![CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/)
