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
