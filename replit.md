# FOODIMALS GUESSING GAME

## Overview

Foodimals is a premium-quality educational guessing game that combines food and animals into fun hybrid characters. Players guess the names of "Foodimals" (like Tacodile = Taco + Crocodile), collect characters, earn XP and coins, and compete on global leaderboards.

**Current State:** Fully functional web application with 60 unique Foodimals, player accounts, progression system, and all core features implemented.

## Project Architecture

```
foodimals/
├── app.py                  # Flask web application (main entry)
├── main.py                 # Legacy console game entry
├── templates/
│   └── index.html          # Main game HTML template
├── static/
│   ├── css/
│   │   └── style.css       # Game styling (gradients, animations)
│   └── js/
│       └── game.js         # Frontend game logic
├── src/
│   ├── models/             # Data models
│   │   ├── foodimal.py     # Foodimal class with rarity, difficulty
│   │   └── player.py       # Player class with stats, achievements
│   ├── services/           # Business logic
│   │   ├── database_service.py  # SQLite persistence layer
│   │   └── game_service.py      # Core game mechanics
│   ├── data/               # Game content
│   │   └── foodimals_db.py      # 60 unique Foodimals database
│   └── ui/                 # TUI utilities (legacy)
│       ├── display.py      # TUI display utilities
│       └── animations.py   # Text animations and effects
├── BUSINESS_PLAN.md        # Complete business strategy
├── pyproject.toml          # Python project configuration
└── foodimals_game.db       # SQLite database (created at runtime)
```

## Web Application Features

### Frontend (Browser-based)
- Beautiful gradient UI with modern design
- Login, Register, and Guest play options
- Responsive design for mobile and desktop
- Animated transitions and feedback
- Color-coded rarity badges

### Backend (Flask API)
- RESTful API endpoints for all game actions
- Session-based authentication
- SQLite database persistence
- Real-time game state management

## Key Features

### Implemented Features
- **60 Unique Foodimals** - Each with name, description, hints, rarity, difficulty
- **Player Accounts** - Login, registration, guest mode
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

### Foodimal Rarities
- Common (gray) - Basic characters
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

The web version runs on port 5000:
```bash
python app.py
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main game page |
| `/api/register` | POST | Create new account |
| `/api/login` | POST | Login existing user |
| `/api/guest` | POST | Play as guest |
| `/api/start_game` | POST | Start a new game round |
| `/api/guess` | POST | Submit a guess |
| `/api/hint` | POST | Request a hint |
| `/api/collection` | GET | Get player's collection |
| `/api/leaderboard` | GET | Get global rankings |
| `/api/shop` | GET | Get shop items |
| `/api/achievements` | GET | Get achievements |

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

## User Preferences
- Clean, modular code architecture
- Comprehensive error handling
- Scalable design patterns
- Production-grade quality

## Recent Changes
- December 2024: Converted to Flask web application
- Beautiful gradient UI with responsive design
- RESTful API with session management
- All 60 Foodimals with progression system

## Technical Stack
- Python 3.10+
- Flask 3.x (web framework)
- SQLite3 (database)
- HTML5/CSS3/JavaScript (frontend)
- No external dependencies beyond Flask

## Brand Assets
The Tacodile serves as the primary mascot. Color scheme: Orange (#FF6B35), Green (#7CB518), Purple (#5B2C6F).
