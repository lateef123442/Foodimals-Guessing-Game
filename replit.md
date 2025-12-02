# FOODIMALS GUESSING GAME

## Overview

Foodimals is a premium-quality educational guessing game that combines food and animals into fun hybrid characters. Players guess the names of "Foodimals" (like Tacodile = Taco + Crocodile), collect characters, earn XP and coins, and compete on global leaderboards.

**Current State:** Fully functional TUI (Text User Interface) game with 60 unique Foodimals, player accounts, progression system, and all core features implemented.

## Project Architecture

```
foodimals/
├── main.py                 # Main game entry point
├── src/
│   ├── models/             # Data models
│   │   ├── foodimal.py     # Foodimal class with rarity, difficulty
│   │   └── player.py       # Player class with stats, achievements
│   ├── services/           # Business logic
│   │   ├── database_service.py  # SQLite persistence layer
│   │   └── game_service.py      # Core game mechanics
│   ├── data/               # Game content
│   │   └── foodimals_db.py      # 60 unique Foodimals database
│   └── ui/                 # User interface
│       ├── display.py      # TUI display utilities
│       └── animations.py   # Text animations and effects
├── BUSINESS_PLAN.md        # Complete business strategy
├── pyproject.toml          # Python project configuration
└── foodimals_game.db       # SQLite database (created at runtime)
```

## Key Features

### Implemented Features
- **60 Unique Foodimals** - Each with name, description, hints, rarity, difficulty
- **Player Accounts** - Login, registration, password hashing
- **Level System** - Easy, Medium, Hard, Legendary difficulties
- **XP & Coins** - Earn rewards for correct guesses
- **Progression** - Level up to unlock higher difficulties
- **Daily Challenges** - 2x XP bonus, streak tracking
- **Hint System** - 3 hints per round (reduces rewards)
- **Collection System** - Track discovered Foodimals
- **Leaderboards** - Global rankings by score and XP
- **Achievements** - 12 unlockable achievements
- **Shop System** - Purchase legendary Foodimals
- **Persistent Storage** - SQLite database saves all progress
- **Colorful TUI** - ANSI colors, ASCII art, animations

### Foodimal Rarities
- Common (white) - Basic characters
- Uncommon (green) - Slightly harder to find
- Rare (blue) - Challenging puns
- Epic (purple) - Complex wordplay
- Legendary (gold) - Ultra rare, purchasable

### Difficulty Levels
- Easy (Level 1+) - Simple food-animal combos
- Medium (Level 5+) - More creative puns
- Hard (Level 10+) - Obscure references
- Legendary (Level 20+) - Expert wordplay

## Running the Game

The game runs as a console application:
```bash
python main.py
```

## Development Notes

### Database
- Uses SQLite for persistence (foodimals_game.db)
- Stores players, leaderboards, game sessions
- Automatically created on first run

### Adding New Foodimals
Edit `src/data/foodimals_db.py` and add to the list:
```python
Foodimal(
    id=61,
    name="NewFoodimal",
    food_part="Food",
    animal_part="Animal",
    description="A fun description!",
    difficulty=Difficulty.MEDIUM,
    rarity=Rarity.UNCOMMON,
    hints=["Hint 1", "Hint 2", "Hint 3"],
    fun_fact="An interesting fact!"
)
```

### Future Enhancements
- Web/Mobile conversion (Flask/React Native)
- Multiplayer mode
- Real-time battles
- Trading system
- AR features
- Sound effects

## User Preferences
- Clean, modular code architecture
- Comprehensive error handling
- Scalable design patterns
- Production-grade quality

## Recent Changes
- December 2024: Initial release with full feature set
- 60 Foodimals, complete progression system
- SQLite persistence, leaderboards
- Business plan documentation

## Technical Stack
- Python 3.10+
- SQLite3 (built-in)
- ANSI terminal colors
- No external dependencies required

## Brand Assets
The Tacodile serves as the primary mascot. Color scheme: Orange (#FF6B35), Green (#7CB518), Purple (#5B2C6F).
