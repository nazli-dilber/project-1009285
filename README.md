# Mood Journal
Nazli Dilber Alevli - 1009285

## Database design
- users: id, username, hash
- moods: id, name (happy,sad,angry,calm,tired)
- entries: id, user_id, mood_id, date, note

## Routes
- / : home page, list of my entries
- /register: create an account
- /login: log in
- /logout: log out
- /add: add a new mood entry
- `/edit/<id>`: change an entry 
- /delete: delete an entry 
- /stats: weekly mood statistics

## Page sketch 
![Page sketches](sketch.png)



## What does the app do?
- Mood Journal is a Flask web app. You can save your daily mood with a short note and see your past entries and a weekly summary.

## Who is it for?
- It is for students and other people who want to follow their feelings every day and see how their mood changes.

## What can a user do?
- A user can register and log in, add a mood, see their entries, edit or delete them and open the statistics page.

## Weekly statistics
- The Stats page shows how many times each mood was saved in the last 7 days. The most frequent mood is first. I used my own selection sort for this.

## Files
- app.py: has all the routes of the app and what each one does.
- helpers.py: my helper functions for login check, sorting, database connection and mood check.
- schema.sql: creates the tables and adds the moods.
- requirements.txt: the library to install (Flask).
- .gitignore: files that are not uploaded to GitHub.
- templates/layout.html: the common page with the menu.
- templates/register.html: create an account with a username and password.
- templates/login.html: log in to your account.
- templates/index.html: the list of my entries.
- templates/add.html: add a mood with a date and a note.
- templates/edit.html: change an entry.
- templates/stats.html: weekly statistics.
- static/styles.css: colors and design.
- static/script.js: asks before deleting.
- AI_Log.md: how I used AI.
- README.md: explains the project.
- sketch.png: the first sketch of the pages.



## Algorithm
- I used selection sort in helpers.py. It sorts the weekly moods from the most frequent to the least frequent. It finds the biggest count and puts it first, then does the same with the rest.


## Demo video
https://youtu.be/BW0J-o1KvPQ

## How to run
```
pip install -r requirements.txt
flask run
```
