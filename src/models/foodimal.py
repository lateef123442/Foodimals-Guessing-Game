from enum import Enum
from dataclasses import dataclass, field
from typing import List, Optional
import random


class Rarity(Enum):
    COMMON = "Common"
    UNCOMMON = "Uncommon"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"
    
    @property
    def color(self) -> str:
        colors = {
            Rarity.COMMON: "\033[37m",
            Rarity.UNCOMMON: "\033[32m",
            Rarity.RARE: "\033[34m",
            Rarity.EPIC: "\033[35m",
            Rarity.LEGENDARY: "\033[33m"
        }
        return colors.get(self, "\033[37m")
    
    @property
    def xp_multiplier(self) -> float:
        multipliers = {
            Rarity.COMMON: 1.0,
            Rarity.UNCOMMON: 1.5,
            Rarity.RARE: 2.0,
            Rarity.EPIC: 3.0,
            Rarity.LEGENDARY: 5.0
        }
        return multipliers.get(self, 1.0)
    
    @property
    def coin_reward(self) -> int:
        rewards = {
            Rarity.COMMON: 10,
            Rarity.UNCOMMON: 25,
            Rarity.RARE: 50,
            Rarity.EPIC: 100,
            Rarity.LEGENDARY: 250
        }
        return rewards.get(self, 10)


class Difficulty(Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"
    LEGENDARY = "Legendary"
    
    @property
    def base_xp(self) -> int:
        xp_values = {
            Difficulty.EASY: 10,
            Difficulty.MEDIUM: 25,
            Difficulty.HARD: 50,
            Difficulty.LEGENDARY: 100
        }
        return xp_values.get(self, 10)
    
    @property
    def unlock_level(self) -> int:
        levels = {
            Difficulty.EASY: 1,
            Difficulty.MEDIUM: 5,
            Difficulty.HARD: 10,
            Difficulty.LEGENDARY: 20
        }
        return levels.get(self, 1)


@dataclass
class Foodimal:
    id: int
    name: str
    food_part: str
    animal_part: str
    description: str
    difficulty: Difficulty
    rarity: Rarity
    hints: List[str] = field(default_factory=list)
    fun_fact: str = ""
    image_file: Optional[str] = None
    unlock_cost: int = 0
    
    def get_hint(self, hint_level: int = 0) -> str:
        if not self.hints:
            return f"It's a mix of {self.food_part} and an animal!"
        hint_level = min(hint_level, len(self.hints) - 1)
        return self.hints[hint_level]
    
    def get_scrambled_name(self) -> str:
        name_list = list(self.name.lower())
        random.shuffle(name_list)
        return ''.join(name_list)
    
    def get_partial_name(self, reveal_percent: float = 0.3) -> str:
        name = self.name.lower()
        num_reveal = max(1, int(len(name) * reveal_percent))
        indices = random.sample(range(len(name)), num_reveal)
        result = ['_' if i not in indices else name[i] for i in range(len(name))]
        return ' '.join(result)
    
    def calculate_xp_reward(self, hints_used: int = 0, time_bonus: float = 1.0) -> int:
        base = self.difficulty.base_xp
        rarity_mult = self.rarity.xp_multiplier
        hint_penalty = max(0.5, 1 - (hints_used * 0.15))
        return int(base * rarity_mult * hint_penalty * time_bonus)
    
    def calculate_coin_reward(self, hints_used: int = 0) -> int:
        base = self.rarity.coin_reward
        hint_penalty = max(0.5, 1 - (hints_used * 0.1))
        return int(base * hint_penalty)
    
    def __str__(self) -> str:
        return f"{self.rarity.color}{self.name}\033[0m ({self.rarity.value})"
    
    def display_card(self) -> str:
        reset = "\033[0m"
        color = self.rarity.color
        border = "═" * 40
        return f"""
{color}╔{border}╗{reset}
{color}║{reset} {'⭐' * (list(Rarity).index(self.rarity) + 1)} {self.name.center(30)} {color}║{reset}
{color}╠{border}╣{reset}
{color}║{reset} {self.description[:38].ljust(38)} {color}║{reset}
{color}║{reset} Rarity: {self.rarity.value.ljust(28)} {color}║{reset}
{color}║{reset} Difficulty: {self.difficulty.value.ljust(25)} {color}║{reset}
{color}╚{border}╝{reset}
"""
