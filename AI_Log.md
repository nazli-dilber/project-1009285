## 22.12.2026
Tool: Claude
- prompt: Help me step by step with setup and the database schema.
- What I used: setup steps and commands, the first code of app.py, small file contents, README headings, help with errors
- What I changed / did: I created the files, typed the code, ran the commands and fixed the folder name

## 23.12.2026
-Tool: Claude
-Prompt: help me prepare checkpoint 1.
-what I used: database design and route list


## 24.12.2026
- Tool: Claude
- prompt: I asked how to finish checkpoint 1 and upload it.
- What I used: Claude gave me the first code, the database and route list, a sketch example, fixes and git commands.
what I did: I typed the files, drew the sketch in Paint by looking at the example, and ran the commands.


## 24.12.2026
- TOOL: Claude
- Prompt: How do I make the database tables?
- What I used: Claude gave me the SQL code for the users, moods and entries tables and explained it.

- What I Changed / did: I typed the code, fixed the missing moods table with Claude's help and created the database.

- TOOL: Claude 
- Prompt: Explain HTML from the beginning.
- What I used: Explanations, an example layout from another topic, checking my code.
- What I used: I wrote layout.html myself


## 25.12.2026
- Tool: Claude
- Prompt: How do I the register form?
- What I used: What I used: explanations, a sample form from another topic, and a review of my code. VS Code recommendation.
- What I did: I wrote register.html myself.
-  Claude explained routes and render_template and checked my code. I wrote the register route.
- Claude explained how to read the form and gave me the two lines. I added them and tested the page.
- Claude showed me how to write the validation checks, explained how return works and helped fix the indentation.


## 26.12.2026
 Tool: Claude
- Prompt: "Help me save new users." 
- What I used: an example from another topic, help fixing errors, corrected indentation
- What I did: I adapted the code to my app and tested it.

- Tool: Claude
- Prompt: How do I write the login?
- What I used: a login example, the password check, help with indentation. Some code came from an autocomplete suggestion.
- What I did: I wrote login.html, adapted the login code and tested it.
- Claude explained session, redirect and the secret key, and helped me fix my code.
- Claude gave a logout example from another topic. I wrote my logout route.


## 27.12.2026
- Claude helped me fix add.html and gave me the date, note and button lines.
## 27.12.2026
- Tool: Claude
- Prompt: How do I add a mood entry?
- What I used: help with add.html, the date, note and button lines, an example route from another topic, ready code for the /add route from an AI, help fixing errors
- What I changed / did: I wrote add.html, fixed the table name and indentation and tested it
- Claude gave me an example table loop, I wrote index.html. Claude also gave me the code that creates the database on the first run.


## 30.12.2026
- Tool: Claude
- Prompt: How do I delete an entry and add menu links? (in Turkish)
- What I used: an example delete form and delete route from another topic, help fixing my HTML, explanation of the menu links
- What I changed / did: I adapted the delete code to my app, added the links and tested it

## 30.12.2026 
- Tool: Claude
- Prompt: How to edit a record? 
- Resources used: An example edit link and route from other topics; instructions on how to populate a form with existing values; selected lines for edit.html; identification of incorrect numbers; and the column order in the SELECT query. Some code segments were generated using the auto-complete feature.
- Changes/Actions taken: Added an "Edit" link, created the edit.html file, included the /edit route in app.py, resolved errors, and performed the necessary tests

## 30.12.2026
- Tool: Claude
- Prompt: How do I make weekly statistics?
- What I used: an example GROUP BY query from another topic, help with the weekly filter, checking app.py and stats.html, explanation of GROUP BY and COUNT
- What I changed / did: I wrote the /stats route and stats.html and tested them

## 30.12.2026
- Tool: Claude
- Prompt: How do I write a selection sort?
- What I used: a selection sort example from another topic, help fixing my code, explanation of each line
- What I changed / did: I wrote sort_by_count in helpers.py, fixed it and connected it to the stats page

## 30.12.2026
- Tool: Claude
- Prompt: How do I write a selection sort?
- What I used: a selection sort example from another topic, help fixing my code and indentation, explanation of each line
- What I changed / did: I wrote sort_by_count in helpers.py, connected it to the stats page and tested it

## 30.12.2026
- Tool: Claude
- Prompt: How do I use login_required?
- What I used: the login_required function (Flask docs pattern), explanation and help finding the places in app.py
- What I changed / did: I added it to helpers.py and to my routes, removed the repeated checks and tested it

## 30.12.2026
- Tool: Claude
- Prompt: How can I secure pages and add helper functions?
- Resources/Support: Used the login_required code provided by Claude (based on the Flask documentation model); received assistance in writing the get_db_connection function and troubleshooting errors. When the code became redundant/repetitive, Claude rewrote the entire app.py file in a clean, organized way (since I couldn't locate some of my own errors and had accidentally deleted parts of the code, Claude reconstructed it by combining the code I had previously shared).
- Actions / Changes: Added the decorator and the helper function to my files; subsequently tested the pages to ensure they were functioning correctly.


## 31.12.2026
- Tool: Gemini
- Prompt: How do I write and connect a mood validation function?
- What I used: feedback on my is_valid_mood function, explanation of why to check the mood name instead of mood_id, and the exact lines to connect it to /add and /edit
- What I changed / did: I fixed the capitalization in valid_moods inside helpers.py, imported is_valid_mood in app.py, added the SELECT name check and db.close() to both /add and /edit routes, and tested it


## 01.01.2027
- Tool: Claude, Gemini
- Prompt: How do I style my website? 
- What I used: Claude gave me the viewport and stylesheet lines and a CSS example with a list of selectors and properties. Gemini helped me find colors and color codes and explained how CSS works.
- What I changed / did: I wrote styles.css by looking at Claude's examples, chose the colors and tested it

## 01.01.2027
- Tool: Claude
- Prompt: How do I ask for confirmation before deleting?
- What I used: an example confirm script from another topic, help placing the script tag, explanation of the "block defined twice" error
- What I changed / did: I wrote script.js, added the delete-form class in index.html, found and deleted the duplicated code in layout.html with Claude's help and tested it


## 01.01.2027
- Tool: Claude
- Prompt: Help me write the README .
- What I used: translation and corrections. For the algorithm part, Claude explained it first, then translated my explanation and filled in the missing parts.
- What I changed / did: I answered the questions, explained the files and the algorithm in my own words and added the text to README.md


## 02.01.2027
- Tool: Claude
- Prompt: How do I change the colors to moss green and gold? 
- What I used: color suggestions and which CSS parts to change
- What I changed / did: I changed styles.css and tested it