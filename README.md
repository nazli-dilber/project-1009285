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
- /edit: change an entry 
- /delete: delete an entry 
- /stats: weekly mood statistics

## Page sketch 
![Page sketches](sketch.png)



## What does the app do?
Mood Journal is a Flask web app. You can save your daily mood with a short note and see your past entries and a weekly summary.

## Who is it for?
It is for students and other people who want to follow their feelings every day and see how their mood changes.

## What can a user do?
A user can register and log in, add a mood, see their entries, edit or delete them and open the statistics page.

## Weekly statistics
The Stats page shows how many times each mood was saved in the last 7 days. The most frequent mood is first. I used my own selection sort for this.
