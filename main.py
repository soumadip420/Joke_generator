import requests

# ─── Colors ────────────────────────────────────────────────────────────────────

RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[36m"
YELLOW = "\033[33m"
GREEN  = "\033[32m"
MAGENTA= "\033[35m"
BLUE   = "\033[34m"
RED    = "\033[31m"

COLORS = [CYAN, YELLOW, GREEN, MAGENTA, BLUE, RED]

# ─── Decorations ───────────────────────────────────────────────────────────────

def print_header(title):
    print(f"\n{CYAN}{BOLD}" + "=" * 40 + RESET)
    print(f"{CYAN}{BOLD}{title.center(40)}{RESET}")
    print(f"{CYAN}{BOLD}" + "=" * 40 + RESET)

def pause():
    input(f"\n{BLUE}{BOLD}Press Enter to continue...{RESET}")

def print_joke_separator(index):
    color = COLORS[(index - 1) % len(COLORS)]
    print(f"\n{color}{BOLD}  😂 Joke {index} " + "-" * 28 + RESET)

# ─── URL Builder ───────────────────────────────────────────────────────────────

def build_url(category, amount, joke_type):
    base_url = "https://v2.jokeapi.dev/joke/"
    if category == "":
        category = "Any"
    url = f"{base_url}{category}?amount={amount}"
    if joke_type != "Any":
        url += f"&type={joke_type}"
    return url

# ─── Fetch Jokes ───────────────────────────────────────────────────────────────

def fetch_jokes(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: server returned {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching jokes: {e}")
        return None

# ─── Display Jokes ─────────────────────────────────────────────────────────────

def display_jokes(data):
    if not data:
        print("No joke data received")
        return

    print_header("Here Are Your Jokes")

    # Multiple jokes response
    if "jokes" in data:
        for i, joke in enumerate(data["jokes"], 1):
            color = COLORS[(i - 1) % len(COLORS)]
            print_joke_separator(i)
            if joke.get("type") == "twopart":
                print(f"{color}  Q: {joke['setup']}{RESET}")
                print(f"{YELLOW}  A: {joke['delivery']}{RESET}")
            else:
                print(f"{color}  {joke['joke']}{RESET}")

    # Single joke response
    elif data.get("type") == "single":
        print_joke_separator(1)
        print(f"{CYAN}  {data['joke']}{RESET}")
    elif data.get("type") == "twopart":
        print_joke_separator(1)
        print(f"{CYAN}  Q: {data['setup']}{RESET}")
        print(f"{YELLOW}  A: {data['delivery']}{RESET}")

    print(f"\n{CYAN}{BOLD}" + "=" * 40 + RESET)

# ─── Main Menu ─────────────────────────────────────────────────────────────────

def main_menu():
    print_header("😂  Welcome to Joke Generator  😂")

    while True:
        print("\n┌─────────────────────────┐")
        print("│  1. 🎭 Get Jokes         │")
        print("│  2. 🚪 Exit              │")
        print("└─────────────────────────┘")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            # ── Category Selection ──
            categories = {
                "1": "Any",
                "2": "Programming",
                "3": "Misc",
                "4": "Dark",
                "5": "Pun",
                "6": "Spooky",
                "7": "Christmas"
            }
            print_header("Select a Category")
            for key, value in categories.items():
                print(f"  {key}. {value}")
            cat_choice = input("\nEnter your choice: ").strip()
            category = categories.get(cat_choice, "Any")

            # ── Amount ──
            amount = input("\nHow many jokes do you want? ").strip()

            # ── Joke Type Selection ──
            joke_types = {
                "1": "Any",
                "2": "single",
                "3": "twopart"
            }
            print_header("Select a Joke Type")
            for key, value in joke_types.items():
                print(f"  {key}. {value}")
            type_choice = input("\nEnter your choice: ").strip()
            joke_type = joke_types.get(type_choice, "Any")

            # ── Fetch and Display ──
            url = build_url(category, amount, joke_type)
            data = fetch_jokes(url)
            display_jokes(data)
            pause()

        elif choice == "2":
            print_header("Goodbye! Stay Laughing 😄")
            break
        else:
            print("  ❌ Invalid choice. Please try again")

main_menu()
