from dataclasses import dataclass, field
from typing import Dict, List, Set, Optional
from datetime import datetime, date
import json
import hashlib


@dataclass
class PlayerStats:
    games_played: int = 0
    games_won: int = 0
    total_guesses: int = 0
    correct_guesses: int = 0
    hints_used: int = 0
    perfect_rounds: int = 0
    current_streak: int = 0
    best_streak: int = 0
    fastest_guess_time: float = 999.0
    total_play_time: float = 0.0
    daily_challenges_completed: int = 0
    
    @property
    def accuracy(self) -> float:
        if self.total_guesses == 0:
            return 0.0
        return (self.correct_guesses / self.total_guesses) * 100
    
    @property
    def win_rate(self) -> float:
        if self.games_played == 0:
            return 0.0
        return (self.games_won / self.games_played) * 100
    
    def to_dict(self) -> Dict:
        return {
            'games_played': self.games_played,
            'games_won': self.games_won,
            'total_guesses': self.total_guesses,
            'correct_guesses': self.correct_guesses,
            'hints_used': self.hints_used,
            'perfect_rounds': self.perfect_rounds,
            'current_streak': self.current_streak,
            'best_streak': self.best_streak,
            'fastest_guess_time': self.fastest_guess_time,
            'total_play_time': self.total_play_time,
            'daily_challenges_completed': self.daily_challenges_completed
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'PlayerStats':
        return cls(**data)


@dataclass
class Player:
    username: str
    password_hash: str = ""
    xp: int = 0
    coins: int = 100
    level: int = 1
    stats: PlayerStats = field(default_factory=PlayerStats)
    unlocked_foodimals: Set[int] = field(default_factory=set)
    collected_foodimals: Set[int] = field(default_factory=set)
    achievements: List[str] = field(default_factory=list)
    last_daily_challenge: Optional[str] = None
    daily_challenge_streak: int = 0
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_login: str = field(default_factory=lambda: datetime.now().isoformat())
    
    XP_PER_LEVEL = 100
    LEVEL_MULTIPLIER = 1.5
    
    @staticmethod
    def hash_password(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password: str) -> bool:
        return self.password_hash == self.hash_password(password)
    
    def set_password(self, password: str):
        self.password_hash = self.hash_password(password)
    
    @property
    def xp_for_next_level(self) -> int:
        return int(self.XP_PER_LEVEL * (self.LEVEL_MULTIPLIER ** (self.level - 1)))
    
    @property
    def xp_progress(self) -> float:
        return (self.xp / self.xp_for_next_level) * 100
    
    @property
    def rank_title(self) -> str:
        titles = [
            (1, "Foodimal Newbie"),
            (5, "Foodimal Explorer"),
            (10, "Foodimal Hunter"),
            (15, "Foodimal Expert"),
            (20, "Foodimal Master"),
            (30, "Foodimal Champion"),
            (40, "Foodimal Legend"),
            (50, "Foodimal God"),
            (75, "Foodimal Overlord"),
            (100, "Supreme Foodimal")
        ]
        for level, title in reversed(titles):
            if self.level >= level:
                return title
        return "Foodimal Newbie"
    
    def add_xp(self, amount: int) -> bool:
        self.xp += amount
        leveled_up = False
        while self.xp >= self.xp_for_next_level:
            self.xp -= self.xp_for_next_level
            self.level += 1
            leveled_up = True
            self.coins += self.level * 10
        return leveled_up
    
    def add_coins(self, amount: int):
        self.coins += amount
    
    def spend_coins(self, amount: int) -> bool:
        if self.coins >= amount:
            self.coins -= amount
            return True
        return False
    
    def unlock_foodimal(self, foodimal_id: int, cost: int = 0) -> bool:
        if cost > 0 and not self.spend_coins(cost):
            return False
        self.unlocked_foodimals.add(foodimal_id)
        return True
    
    def collect_foodimal(self, foodimal_id: int):
        self.collected_foodimals.add(foodimal_id)
    
    def add_achievement(self, achievement: str):
        if achievement not in self.achievements:
            self.achievements.append(achievement)
    
    def can_play_daily_challenge(self) -> bool:
        today = date.today().isoformat()
        return self.last_daily_challenge != today
    
    def complete_daily_challenge(self):
        today = date.today().isoformat()
        yesterday = date.today()
        
        if self.last_daily_challenge:
            last_date = date.fromisoformat(self.last_daily_challenge)
            diff = (yesterday - last_date).days
            if diff == 1:
                self.daily_challenge_streak += 1
            elif diff > 1:
                self.daily_challenge_streak = 1
        else:
            self.daily_challenge_streak = 1
        
        self.last_daily_challenge = today
        self.stats.daily_challenges_completed += 1
    
    def update_login(self):
        self.last_login = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        return {
            'username': self.username,
            'password_hash': self.password_hash,
            'xp': self.xp,
            'coins': self.coins,
            'level': self.level,
            'stats': self.stats.to_dict(),
            'unlocked_foodimals': list(self.unlocked_foodimals),
            'collected_foodimals': list(self.collected_foodimals),
            'achievements': self.achievements,
            'last_daily_challenge': self.last_daily_challenge,
            'daily_challenge_streak': self.daily_challenge_streak,
            'created_at': self.created_at,
            'last_login': self.last_login
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Player':
        stats = PlayerStats.from_dict(data.get('stats', {}))
        return cls(
            username=data['username'],
            password_hash=data.get('password_hash', ''),
            xp=data.get('xp', 0),
            coins=data.get('coins', 100),
            level=data.get('level', 1),
            stats=stats,
            unlocked_foodimals=set(data.get('unlocked_foodimals', [])),
            collected_foodimals=set(data.get('collected_foodimals', [])),
            achievements=data.get('achievements', []),
            last_daily_challenge=data.get('last_daily_challenge'),
            daily_challenge_streak=data.get('daily_challenge_streak', 0),
            created_at=data.get('created_at', datetime.now().isoformat()),
            last_login=data.get('last_login', datetime.now().isoformat())
        )
    
    def display_profile(self) -> str:
        bar_length = 20
        filled = int(bar_length * (self.xp_progress / 100))
        bar = "█" * filled + "░" * (bar_length - filled)
        
        return f"""
╔══════════════════════════════════════════════════╗
║  👤 {self.username.center(43)} ║
╠══════════════════════════════════════════════════╣
║  🎖  {self.rank_title.ljust(43)} ║
║  📊 Level: {str(self.level).ljust(37)} ║
║  ⭐ XP: [{bar}] {self.xp}/{self.xp_for_next_level}  ║
║  💰 Coins: {str(self.coins).ljust(37)} ║
╠══════════════════════════════════════════════════╣
║  📈 STATS                                        ║
║  Games Played: {str(self.stats.games_played).ljust(33)} ║
║  Win Rate: {f"{self.stats.win_rate:.1f}%".ljust(37)} ║
║  Accuracy: {f"{self.stats.accuracy:.1f}%".ljust(37)} ║
║  Best Streak: {str(self.stats.best_streak).ljust(34)} ║
║  Foodimals Collected: {str(len(self.collected_foodimals)).ljust(26)} ║
╚══════════════════════════════════════════════════╝
"""
