# Gaming Leaderboard

A gaming leaderboard web application built using Django.

This project implements a backend API and frontend leaderboard dashboard for game score submission and display.

![alt text](image.png)

---

# Features

## Backend Features

* Create or update player scores
* Maintain highest score per player per game
* Track latest submitted score
* Dynamic leaderboard fetching
* Optional leaderboard limit parameter
* Proper database relationships using Django ORM

---

## Frontend Features

* Futuristic gaming-inspired UI
* Responsive design for:
  * Mobile
  * Tablet
  * Desktop
* Dynamic leaderboard fetching
* Game-specific leaderboard display
* Rank visualization

---

# Tech Stack

* Python
* Django
* SQLite
* HTML
* CSS

---

# Project Structure

```text id="dz3pzh"
project/
│
├── leaderboard/
│   ├── migrations/
│   ├── templates/
│   │   ├── leaderboard.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│
├── project/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│
├── db.sqlite3
├── manage.py
```

---

# Database Schema

## User Table

| Field    | Type        |
| -------- | ----------- |
| user_id  | Primary Key |
| username | CharField   |

---

## Game Table

| Field     | Type        |
| --------- | ----------- |
| game_id   | Primary Key |
| game_name | CharField   |

---

## Leaderboard Table

| Field         | Type             |
| ------------- | ---------------- |
| user          | ForeignKey(User) |
| game          | ForeignKey(Game) |
| latest_score  | IntegerField     |
| highest_score | IntegerField     |
| updated_at    | DateTimeField    |

---

# Setup Instructions

## 1. Clone Repository

```bash id="jlwm9p"
git clone <repository-url>
```

---

## 2. Create Virtual Environment

```bash id="jlwm3m"
python -m venv venv
```

Activate virtual environment:

### Windows

```bash id="e3tlkv"
venv\Scripts\activate
```

### Linux / Mac

```bash id="9bqjlwm"
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash id="9w8z8l"
pip install -r requirements.txt
```

---

## 4. Run Migrations

```bash id="jlwm2w"
python manage.py makemigrations
python manage.py migrate
```

---

## 5. Start Server

```bash id="jlwm4k"
python manage.py runserver
```

---

# Routes

| Route                      | Description                |
| ---------------------------| -------------------------- |
| `/`                        | Home Page                  |
| `/get-game-leaderboard/`   | Leaderboard Dashboard      |
| `/enter-leaderboard/`      | Batch Score Submission API |

---

# Leaderboard Fetching

## Fetch Full Leaderboard

```text id="6o8v0m"
/get-game-leaderboard/?game_id=1
```

---

## Fetch Limited Leaderboard

```text id="1jlwm"
/get-game-leaderboard/?game_id=1&limit=3
```

This returns only the top 3 players.

---

# Batch Score Submission API

## Endpoint

```text id="jlwm7y"
POST /submit-scores/
```

---

## Request Body

```json id="jlwm5e"
{
    "game_id": 1,
    "scores": [
        {
            "user_id": 1,
            "score": 450
        },
        {
            "user_id": 2,
            "score": 820
        }
    ]
}
```

---

## Example CURL

```bash id="jlwm7n"
curl -X POST http://127.0.0.1:8000/enter-leaderboard/ -H "Content-Type: application/json" -d "{\"game_id\":1,\"scores\":[{\"user_id\":1,\"score\":450},{\"user_id\":2,\"score\":820}]}"
```

---

# Sample Data Creation

## Open Django Shell

```bash id="jlwm1a"
python manage.py shell
```

---

## Create Sample Users

```python id="7a7v4h"
from leaderboard.models import User

for i in range(1, 11):
    User.objects.create(
        username=f"user{i}"
    )
```

---

## Create Sample Games

```python id="jlwm9q"
from leaderboard.models import Game

Game.objects.create(game_name="BGMI")
Game.objects.create(game_name="Valorant")
```

---

# Responsive UI

The frontend is fully responsive and supports:

* Mobile devices
* Tablets
* Desktop screens
---

# Future Improvements

* JWT Authentication
* Match History Tracking
* Real-time Leaderboards
* WebSocket Support
* Player Profiles
* Pagination
* Advanced Filtering
* Search Functionality

---

# Assumptions Made

* Each user can have only one leaderboard entry per game
* Highest score is preserved permanently
* Latest score updates on every submission
* Users appear on leaderboard only after playing a game

---

# Author

Developed using Django to demonstrate:

* Backend API development
* Database design
* Frontend/backend integration
* Responsive UI development
* Gaming leaderboard systems
