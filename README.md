# Python Projects 

I’m currently learning Python through hands-on projects. In this repository, I practice turning requirements into working prototypes, applying business rules, and working with CSV and JSON data. My goal is to use Python to compare records, identify discrepancies, and automate repetitive tasks.

[Featured projects](#featured-projects) · [Project previews](#project-previews) · [System workflows](#system-workflows) · [Full project index](#beginner) · [Run a project](#running-a-project)

## Featured projects

| Project | Try this | What the system does |
| --- | --- | --- |
| [Snake Game with High Score](Intermediate/Day-24%7D%20Snake%20High%20Score%20and%20Mail%20Merge/Snake%20High%20Score/) | Beat the saved record, end the round, and relaunch the game. | Applies the high-score rule on collision and persists the record in a text file. Separate classes handle movement, food placement, and scoring. |
| [Password Manager](Intermediate/Day-29%7D%20Password%20Manager/) | Save a fictional login for `example.com`, then look it up by website. | Validates required fields, stores the record in JSON, and uses the website as the lookup key. |
| [Flash Cards](Intermediate/Day-31%7D%20Flash%20Cards/) | Wait for the translation, mark a word as known, and reopen the app. | Uses a timer to flip the card and saves the remaining review queue to CSV. |


## Project previews

### Snake Game with High Score

![Snake gameplay and high score](./assets/snake-square-255.gif)

### Password Manager

![Password Manager form with search, generation, and save controls](./assets/password-manager-square-255.png)

### Flash Cards

![French vocabulary flash card](./assets/flash-cards-square-255.gif)

## System workflows

### Snake Game with High Score

```mermaid
flowchart LR
    A[Play round] --> B[Wall or body collision]
    B --> C[Compare run score and saved record]
    C --> D[Save the higher score]
    D --> E[Reset the round]
```

### Password Manager

```mermaid
flowchart LR
    A[Enter website] --> B{User action}
    B -->|Save| C[Validate required fields]
    C -->|Valid| D[Write record to JSON]
    B -->|Search| E[Look up website in JSON]
    E -->|Match| F[Display saved record]
    E -->|Missing file or key| G[Display feedback]
```

### Flash Cards

```mermaid
flowchart LR
    A[Load saved queue or base vocabulary] --> B[Show French word]
    B -->|Timer expires| C[Reveal English translation]
    C -->|Known| D[Remove word and save queue to CSV]
    D --> B
    C -->|Needs review| B
```

## Beginner

| Day | Project | Topics |
| --- | --- | --- |
| 1 | [Band Name Generator](Beginner/Day-1%7D%20Band-Name%20Generator/) | String input and formatting |
| 2 | [Tip Calculator](Beginner/Day-2%7D%20Tip%20Calculator/) | Arithmetic and rounding |
| 3 | [Treasure Island](Beginner/Day-3%7D%20Treasure%20Island/) | Conditional branching |
| 4 | [Rock Paper Scissors](Beginner/Day-4%7D%20Rock%20Paper%20Scissors/) | Lists and random choices |
| 5 | [Password Generator](Beginner/Day-5%7D%20Password%20Generator/) | Loops and random sampling |
| 7 | [Hangman](Beginner/Day-7%7D%20Hangman/) | Loops and game state |
| 8 | [Caesar Cipher](Beginner/Day-8%7D%20Ceaser%20Cipher/) | String manipulation |
| 9 | [Blind Auction](Beginner/Day-9%7D%20Blind%20Auction/) | Dictionaries and comparisons |
| 10 | [Calculator](Beginner/Day-10%7D%20Calculator/) | Functions and arithmetic |
| 11 | [Blackjack](Beginner/Day-11%7D%20Blackjack/) | Card scoring and game loops |
| 12 | [Number Guessing Game](Beginner/Day-12%7D%20Number%20Guessing%20Project/) | Random numbers and loops |
| 13 | [Calculator](Beginner/Day-13%7D%20Calculator/) | Calculator practice |
| 14 | [Higher or Lower](Beginner/Day-14%7D%20Higher%20or%20Lower/) | Comparisons and scoring |

## Intermediate

| Day | Project | Topics |
| --- | --- | --- |
| 16 | [Coffee Machine](Intermediate/Day-16%7D%20Coffee%20Machine/) | Object-oriented programming |
| 17 | [Quiz Game](Intermediate/Day-17%7D%20Quiz%20Game/) | Classes and quiz state |
| 18 | [Hirst Painting](Intermediate/Day-18%7D%20Hirst%20Painting/) | Turtle graphics and color palettes |
| 19 | [Turtle Race and Sketch App](Intermediate/Day-19%7D%20Turtle%20Race%20and%20Sketch%20App/) | Turtle graphics and keyboard events |
| 20 | [Snake Game](Intermediate/Day-20%7D%20Snake%20Game/) | Game loops and collision detection |
| 22 | [Pong](Intermediate/Day-22%7D%20Pong/) | Movement, collisions, and scoring |
| 23 | [Turtle Crossing](Intermediate/Day-23%7D%20Turtle%20Crossing/) | Keyboard controls and obstacles |
| 24 | [Snake High Score and Mail Merge](Intermediate/Day-24%7D%20Snake%20High%20Score%20and%20Mail%20Merge/) | File paths and persistent scores |
| 25 | [US States Game](Intermediate/Day-25%7D%20US%20States%20Game/) | CSV data and map labeling |
| 26 | [NATO Phonetic Alphabet](Intermediate/Day-26%7D%20NATO%20Phonetic%20Alphabet/) | pandas and dictionary comprehensions |
| 27 | [Mile to Kilometer Converter](Intermediate/Day-27%7D%20Mile%20to%20Kilometer%20Converter/) | Tkinter inputs and unit conversion |
| 28 | [Pomodoro Timer](Intermediate/Day-28%7D%20Pomodoro%20Timer/) | Tkinter and countdown timers |
| 29 | [Password Manager](Intermediate/Day-29%7D%20Password%20Manager/) | Tkinter and JSON storage |
| 30 | [NATO Alphabet and BMI Calculator](Intermediate/Day-30%7D%20NATO%20Alphabet%20and%20BMI%20Calculator/) | Input validation and exception handling |
| 31 | [Flash Cards](Intermediate/Day-31%7D%20Flash%20Cards/) | Tkinter, CSV files, and progress tracking |

## Intermediate+

| Day | Project | Topics |
| --- | --- | --- |
| 32 | [Automated Birthday Wisher](./Intermediate%2B/Day-32%7D%20Automated%20Birtday%20Wisher/) | SMTP, Automation, Scheduling |
| 33 | [Kanye Quotes App & ISS Overhead Notifier](./Intermediate%2B/Day-33%7D%20Kanye%20Quotes%20App%20%26%20ISS%20OverHead%20Notifier/) | REST API, Tkinter GUI, SMTP |
| 34 | [Quizzler App](./Intermediate%2B/Day-34%7D%20Quizzler%20App/) | REST API, Tkinter GUI, Object-Oriented Programming |
| 35 | [Daily Rain Alert](./Intermediate%2B/Day-35%7D%20Daily%20Rain%20Alert/) | OpenWeather & Twilio APIs, GitHub Actions, Environment Variables |
| 36 | [Stock Trading News Alert](./Intermediate%2B/Day-36%7D%20Stock%20Trading%20News%20Alert/) | REST API Integration, Threshold-Based Alerts, Twilio&Telegram Messaging APIs |
| 37 | [Habit Tracking Project](./Intermediate%2B/Day-37%7D%20Habit%20Tracking%20Project/) | Pixela REST API, HTTP POST/PUT/DELETE, API Token Authentication |

## Running a project

Open the project folder and run `python main.py`. If the script has a different name, use that filename instead. For Flash Cards, install pandas first with `python -m pip install pandas`.
