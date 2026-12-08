# Final Project Submission
### Author: Aidan Lueken

## Dataset Fields 

These choices were determined after examining the data present when manually getting comments off of each subreddit's top post concerning their worst edition.

index,id,subreddit,post_id,edition_focus,comment_text,sentiment,sentiment_confidence,themes,annotation_note,source_url,collection_method,reddit_score,reddit_author,reddit_timestamp,parent_comment_id,sentiment_annotator


| Index | index | Sequential number assigned to each row in the dataset. |
| ID | id | Unique identifier assigned to each comment. |
| Subreddit | subreddit | Name of the Reddit community where the comment was posted. |
| Post ID | post_id | Unique identifier for the Reddit post containing the discussion. |
| Edition Focus | edition_focus | Identifies the tabletop RPG edition or editions discussed in the comment. |
| Comment Text | comment_text | Original text of the Reddit comment. |
| Sentiment | sentiment | Categorizes the overall attitude expressed toward the edition or topic. |
| Sentiment Confidence | sentiment_confidence | Indicates the confidence level of the assigned sentiment classification. |
| Themes | themes | Identifies the main subjects or topics discussed in the comment. |
| Annotation Note | annotation_note | Provides additional context or reasoning behind the comment's annotations. |
| Source URL | source_url | Link to the original Reddit discussion where the comment was collected. |
| Collection Method | collection_method | Describes how the comment was obtained for the dataset. |
| Reddit Score | reddit_score | Records the Reddit score of the comment at the time of collection, when available. |
| Reddit Author | reddit_author | Records the username of the person who posted the comment, when available. |
| Reddit Timestamp | reddit_timestamp | Records when the comment was originally posted, when available. |
| Parent Comment ID | parent_comment_id | Identifies the comment that the current comment directly replies to, when available. |
| Sentiment Annotator | sentiment_annotator | Identifies who or what assigned the sentiment classification. |