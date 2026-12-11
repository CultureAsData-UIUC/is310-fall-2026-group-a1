# Instructor Feedback for Milestone 2

I like the pivot from measuring popularity to investigating what players value about D&D 4e and Pathfinder. Questions about complexity, accessibility, and tactical combat give you a much more interesting way to explore these communities than engagement counts alone. There is a useful cultural question here about what people think a roleplaying game *should* be and how those expectations shape their responses to different editions.

## Initial Custom Dataset & Interpretation

I appreciate that you preserved the original comment text alongside themes, confidence, and annotation notes. This makes it possible to compare your interpretation with the underlying language, which is especially important for a project about people’s opinions.

My biggest question is how much of the annotation you have personally reviewed. All 54 records currently identify the annotator as an assistant and say that manual review is needed. I appreciate the transparency, but I want to see your thinking here too. Which suggestions do you agree with? Which would you change or reject, and why?

I would keep the initial suggestions separate from your reviewed labels. You could add a review status and a short explanation of changes, especially for difficult cases. You don’t need a lengthy explanation for every straightforward comment, but a few worked examples would help me understand how you are making these decisions.

I’m also curious what “sentiment” is directed toward. Is someone evaluating an entire edition, a specific mechanic, the publisher, or other players? Someone might enjoy tactical combat while finding the rules inaccessible, or dislike an edition while appreciating the community around it. Those tensions seem particularly valuable for your question, and you might consider whether an overall positive or negative label captures what you actually want to investigate.

### Selection and Dataset Documentation

I’d like more detail about why you chose these two threads and these particular comments. Did you collect every comment, select comments that mentioned certain topics, or exclude short responses? Did you keep replies as well as top-level comments?

These choices matter because the discussion topic itself may encourage particular responses. A thread asking people to defend an unpopular edition could produce a different picture from one asking why they stopped playing it. Your sample can support a useful close reading of these discussions, but it cannot establish what the entire D&D or Pathfinder community thinks.

The field descriptions are a useful start. I would also add definitions and examples for your theme and sentiment labels. For example, what distinguishes a comment about “complexity” from one about “accessibility”? Can a comment receive both labels? Are these categories based on the language people use, your interpretation, or a combination?

Eight sentiment values are currently blank and I would explain whether that means unreviewed, uncertain, mixed, or not applicable. Those are different situations, so I wouldn’t automatically combine them. You should also standardize capitalization across sentiment and confidence values so that a program doesn’t count differently capitalized versions as separate categories.

### Provenance and Discussion Context

The README links both threads, which is helpful, but 23 records are missing a source URL. So please add the appropriate source link to each row and, where possible, a permalink to the individual comment.

I would also clarify which identifiers come from Reddit and which you created for your dataset. A local identifier such as `C001` is useful for organizing your records, but it does not independently identify the original comment.

Reply context could be particularly important here. A comment that appears negative on its own might be disagreeing with another commenter rather than criticizing the game. So you might think about how you could preserve enough context to interpret those cases—for example, a parent-comment reference or a brief contextual note.

For metadata you have intentionally omitted or could not obtain, you should explain that choice in the documentation. A blank field should not leave readers guessing whether the information was unavailable, excluded, or simply not collected yet.

## Computational Work

I don’t see a computational artifact in the folder yet. You describe plans to use pandas and matplotlib, but please include a script or notebook that supports the work you are doing with the current dataset.

One option is developing a data entry interface that might help you think carefully about what you want to collect and how. Another option would be code for checking missing values, duplicate identifiers, and inconsistent category labels. You could also use a notebook to compare themes across the two discussions or examine which themes appear together. For example, do comments about tactical combat also discuss complexity, and do those combinations receive different interpretations? 

The computation does not need to be elaborate, but it needs to be part of the final submission, along with instructions for running the code and explaining which files it reads and produces.

## Audit Plan and Scholarly Context

I think the choice of Reddit is relevant but the audit needs a clearer target and a more specific investigation plan. If you are auditing Reddit, what will you examine about how the platform organizes comments, replies, scores, or visibility? How might those structures affect which perspectives become prominent in the discussions you collected? For example, you could investigate whether comment ordering changes the impression a reader gets of a thread, or what is lost when replies are separated from their parent comments. 

Generally though I would suggest trying to narrow your scope so you don't end up trying to audit the entire platform. You might for instance, take a look at one of the Pushshift datasets I mentioned, and use that as your audit piece. Looking at how the data that has been scraped compares to your custom dataset. 

You also still need two or three relevant scholarly sources. Research on tabletop roleplaying communities, edition debates, game rules, or online community discourse could help you refine the question. Happy to help brainstorm citations if you are struggling to find relevant materials!

## Priorities for the Next Stage

You have a useful starting point with this initial dataset. For the next milestone, I would focus on making your own interpretations visible and building on what you learn from reviewing the initial dataset:

- Personally review the assistant-generated annotations and document which labels you accept, change, or reject.
- Explain how you selected comments, define your categories, and clarify what sentiment is directed toward.
- Restore missing source links and preserve relevant reply context.
- Plan additional collection around threads that offer contrasting perspectives on the same mechanics or editions.
- Include a working script or notebook with instructions for running it.
- Narrow your audit to a specific source or dataset and connect relevant scholarship to your research choices.

I’m excited to see how this develops! Your focus on what players value gives you room to explore disagreements that a simple popularity measure would miss. Making your own reasoning more visible will help bring that cultural complexity into the project.
