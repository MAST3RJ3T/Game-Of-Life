# The Game of Life
## Text-Based Board Game (Python)

A text version of the board game *The Game of Life*, played in the terminal. 2 to 4 players take
turns spinning a spinner, moving along their own path, and making choices about their career,
family, and how much risk to take. Landing on a space can earn or cost money. Whoever retires with
the most money wins.

By: **Tej Patel**

Completed December 10, 2022

---

## Running the Game

The only dependency is [`colorama`](https://pypi.org/project/colorama/), which is used for the
coloured terminal output.

```
pip install colorama
python main.py
```

The game clears the screen between turns with `os.system('clear')`, so it is meant to be run in a
terminal that understands that command (macOS, Linux, or an online IDE like Replit, which is where
it was written).

---

## Gameplay

Every player starts with **$200,000**. On a turn you spin the spinner (a random number from 1 to
10), move that many spaces, and whatever space you land on happens right away.

### Choosing a path

Players do not all follow the same board. Each player's path is built up piece by piece as they
make choices, so two players can be on completely different routes.

| Choice | When it happens | What it does |
| --- | --- | --- |
| Career or College | At the start | Career is 51 spaces with lower salaries. College is 61 spaces and costs $100K, but pays more |
| Graduation | College path, space 6 | Pick one of two college jobs |
| Night School | Space 10 (career) or 20 (college) | Costs $100K and lets you swap your job for a college job |
| Family or Normal | Space 20 (career) or 30 (college) | Family has more babies and houses on it |
| Spin for Kids | Space 30 (career) or 40 (college) | Family path only — spin for 0 to 3 kids |
| Risky or Safe | Space 35 (career) or 45 (college) | Risky adds spaces that gain or lose $100K to $300K |

Jobs are offered two at a time from a shared list, so a job another player already took will not
come up again.

### Spaces

| Space | What happens |
| --- | --- |
| Action Card | Draw a card. Worth $100K each at the end of the game |
| Payday | Collect your salary |
| House | Choose between two houses, or buy neither |
| Baby / Twins | Add 1 or 2 kids. Each kid is worth $50K at the end |
| Gain / Lose | Risky path only — gain or lose $100K to $300K |
| Retirement | The last space. Your final total is added up |

If your money ever drops below $0, the game automatically takes out $50K loans until you are back in
the positive. Each loan costs $60K at the end.

### Action cards

There are four kinds of action card, picked at random:

| Type | What it does |
| --- | --- |
| Lose | Pay the bank $20K to $70K |
| Gain | Collect $40K to $120K from the bank |
| Question | A trivia question. Right answer pays out, wrong answer costs you half |
| Spin | Spin for money, using one of three different payout scales |

Cards are removed from the deck once drawn, so you never get the same one twice.

### Winning

The first player to retire gets a $400K bonus, second gets $300K, and so on. Final totals are:

```
cash + retirement bonus + ($100K x action cards) + ($50K x kids) + house sale prices - ($60K x loans)
```

Once everyone has retired, the standings are printed from first to last.

---

## Project Structure

| File | What it does |
| --- | --- |
| `main.py` | Entry point. Runs the intro, the game, and the play-again loop |
| `intro.py` | Opening message, player count, player names, the rules, and the ready check |
| `game.py` | The main game loop. Tracks every player's money, position, job, kids, houses, and loans, handles landing on spaces, and prints the final standings |
| `choicesFunc.py` | Builds each player's path and handles the choices along it (career/college, night school, family/normal, risky/safe) |
| `spacesFunc.py` | Buying houses and the spin for kids |
| `aCard.py` | The action card decks and drawing a card |
| `opening.txt` | Scratch file the program writes the opening message and player names to, then reads back |

### How player state is tracked

All player data is kept in parallel lists, one entry per player, indexed by whose turn it is. Money,
position, job, salary, kids, houses, loans, and the player's path all line up by index.

Each player also has a **path code**, a short string that records which choices they have made so
far (`c` or `C` for career/college, `N` for night school, `F` or `n` for family/normal, and so on).
The game checks this string along with the player's position to decide when a stop should happen, so
a player only gets each choice once and at the right point on their path. When a player retires,
their entry is removed from every list and the turn order continues with whoever is left.
