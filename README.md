# 😂 Joke Generator (Python + API)

A colorful command-line Joke Generator built with **Python** and the **JokeAPI**. Users can choose joke categories, joke types, and the number of jokes to fetch. The application retrieves jokes from the internet using HTTP requests and displays them in a clean, colorful terminal interface.

---

## ✨ Features

- 🎭 Choose from multiple joke categories
  - Any
  - Programming
  - Misc
  - Dark
  - Pun
  - Spooky
  - Christmas

- 😂 Select joke type
  - Any
  - Single
  - Two Part

- 🔢 Fetch multiple jokes at once

- 🌈 Colorful terminal interface

- ⚡ Fast API requests using the `requests` library

- 🛡 Error handling for:
  - Network errors
  - Server errors
  - Invalid responses

- ⏱ Request timeout support

---

## 🛠 Technologies Used

- Python 3
- Requests
- JokeAPI

---

## 📂 Project Structure

```
Joke_Generator/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Joke_Generator.git
```

Move into the project

```bash
cd Joke_Generator
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python main.py
```

---

## 🎮 Example

```
1. Get Jokes
2. Exit

Select Category:
1. Any
2. Programming
3. Misc
...

How many jokes?
3

Select Joke Type:
1. Any
2. Single
3. Two Part
```

---

## 📚 What I Learned

This project helped me practice:

- Working with REST APIs
- Sending HTTP GET requests
- Handling JSON responses
- Exception handling
- Python functions
- Modular programming
- Building terminal applications
- Error handling and timeouts

---

## 🔮 Future Improvements

- ⭐ Save favorite jokes
- 💾 Store jokes in SQLite
- 🔍 Search saved jokes
- 📊 Joke statistics
- 🎲 Random joke mode
- ❤️ Favorites menu

---

## 🙌 Acknowledgements

- JokeAPI for providing the public joke API
- Python Requests library