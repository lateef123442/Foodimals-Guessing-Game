import random
import time
from dataclasses import dataclass, field
from typing import Optional, List, Tuple
from datetime import datetime, date

from src.models.foodimal import Foodimal, Difficulty, Rarity
from src.models.player import Player
from src.data.foodimals_db import (
    get_all_foodimals, get_foodimals_by_difficulty, 
    get_random_foodimal, get_foodimal_by_id
)


@dataclass
class GameRound:
    foodimal: Foodimal
    hints_used: int = 0
    attempts: int = 0
    start_time: float = field(default_factory=time.time)
    completed: bool = False
    correct: bool = False
    time_taken: float = 0.0
    xp_earned: int = 0
    coins_earned: int = 0


@dataclass
class GameSession:
    player: Player
    difficulty: Difficulty
    rounds: List[GameRound] = field(default_factory=list)
    current_round_index: int = 0
    total_rounds: int = 5
    session_start: float = field(default_factory=time.time)
    is_daily_challenge: bool = False
    used_foodimal_ids: List[int] = field(default_factory=list)
    
    @property
    def current_round(self) -> Optional[GameRound]:
        if 0 <= self.current_round_index < len(self.rounds):
            return self.rounds[self.current_round_index]
        return None
    
    @property
    def total_xp(self) -> int:
        return sum(r.xp_earned for r in self.rounds)
    
    @property
    def total_coins(self) -> int:
        return sum(r.coins_earned for r in self.rounds)
    
    @property
    def correct_guesses(self) -> int:
        return sum(1 for r in self.rounds if r.correct)
    
    @property
    def total_attempts(self) -> int:
        return sum(r.attempts for r in self.rounds)
    
    @property
    def session_time(self) -> float:
        return time.time() - self.session_start
    
    @property
    def is_complete(self) -> bool:
        return self.current_round_index >= self.total_rounds
    
    @property
    def score(self) -> int:
        base_score = self.correct_guesses * 100
        time_bonus = max(0, int((300 - self.session_time) / 10))
        streak_bonus = self._calculate_streak_bonus()
        return base_score + time_bonus + streak_bonus
    
    def _calculate_streak_bonus(self) -> int:
        streak = 0
        max_streak = 0
        for r in self.rounds:
            if r.correct:
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        return max_streak * 25


class GameService:
    MAX_HINTS = 3
    MAX_ATTEMPTS = 5
    
    DAILY_CHALLENGE_ROUNDS = 10
    DAILY_CHALLENGE_XP_BONUS = 2.0
    DAILY_CHALLENGE_COIN_BONUS = 1.5
    
    def __init__(self):
        self.current_session: Optional[GameSession] = None
    
    def can_play_difficulty(self, player: Player, difficulty: Difficulty) -> bool:
        return player.level >= difficulty.unlock_level
    
    def get_available_difficulties(self, player: Player) -> List[Difficulty]:
        return [d for d in Difficulty if self.can_play_difficulty(player, d)]
    
    def start_game(self, player: Player, difficulty: Difficulty, 
                   is_daily: bool = False) -> GameSession:
        
        rounds = self.DAILY_CHALLENGE_ROUNDS if is_daily else 5
        
        self.current_session = GameSession(
            player=player,
            difficulty=difficulty,
            total_rounds=rounds,
            is_daily_challenge=is_daily
        )
        
        self._start_new_round()
        return self.current_session
    
    def _start_new_round(self):
        if not self.current_session or self.current_session.is_complete:
            return
        
        foodimal = get_random_foodimal(
            difficulty=self.current_session.difficulty,
            exclude_ids=self.current_session.used_foodimal_ids
        )
        
        self.current_session.used_foodimal_ids.append(foodimal.id)
        
        round_obj = GameRound(foodimal=foodimal)
        self.current_session.rounds.append(round_obj)
    
    def get_hint(self) -> Tuple[str, int]:
        if not self.current_session or not self.current_session.current_round:
            return "No active game!", 0
        
        round_obj = self.current_session.current_round
        
        if round_obj.hints_used >= self.MAX_HINTS:
            return "No more hints available!", round_obj.hints_used
        
        hint = round_obj.foodimal.get_hint(round_obj.hints_used)
        round_obj.hints_used += 1
        
        return hint, round_obj.hints_used
    
    def get_scrambled_name(self) -> str:
        if not self.current_session or not self.current_session.current_round:
            return ""
        return self.current_session.current_round.foodimal.get_scrambled_name()
    
    def get_partial_name(self) -> str:
        if not self.current_session or not self.current_session.current_round:
            return ""
        return self.current_session.current_round.foodimal.get_partial_name()
    
    def make_guess(self, guess: str) -> Tuple[bool, str, bool]:
        if not self.current_session or not self.current_session.current_round:
            return False, "No active game!", False
        
        round_obj = self.current_session.current_round
        round_obj.attempts += 1
        
        correct_name = round_obj.foodimal.name.lower().strip()
        user_guess = guess.lower().strip()
        
        is_correct = user_guess == correct_name
        
        if is_correct:
            round_obj.completed = True
            round_obj.correct = True
            round_obj.time_taken = time.time() - round_obj.start_time
            
            time_bonus = max(0.5, min(2.0, 30 / max(1, round_obj.time_taken)))
            
            round_obj.xp_earned = round_obj.foodimal.calculate_xp_reward(
                hints_used=round_obj.hints_used,
                time_bonus=time_bonus
            )
            round_obj.coins_earned = round_obj.foodimal.calculate_coin_reward(
                hints_used=round_obj.hints_used
            )
            
            if self.current_session.is_daily_challenge:
                round_obj.xp_earned = int(round_obj.xp_earned * self.DAILY_CHALLENGE_XP_BONUS)
                round_obj.coins_earned = int(round_obj.coins_earned * self.DAILY_CHALLENGE_COIN_BONUS)
            
            self.current_session.player.collect_foodimal(round_obj.foodimal.id)
            
            message = f"Correct! It's {round_obj.foodimal.name}!"
            game_over = self._advance_round()
            
            return True, message, game_over
        
        if round_obj.attempts >= self.MAX_ATTEMPTS:
            round_obj.completed = True
            round_obj.correct = False
            round_obj.time_taken = time.time() - round_obj.start_time
            
            message = f"Out of attempts! It was {round_obj.foodimal.name}!"
            game_over = self._advance_round()
            
            return False, message, game_over
        
        remaining = self.MAX_ATTEMPTS - round_obj.attempts
        closeness = self._calculate_closeness(user_guess, correct_name)
        
        if closeness > 0.7:
            hint = "Very close! Almost there!"
        elif closeness > 0.5:
            hint = "Getting warmer..."
        elif closeness > 0.3:
            hint = "Not quite right..."
        else:
            hint = "That's not it. Try again!"
        
        message = f"{hint} ({remaining} attempts left)"
        return False, message, False
    
    def _calculate_closeness(self, guess: str, answer: str) -> float:
        if not guess or not answer:
            return 0.0
        
        matching_chars = sum(1 for g, a in zip(guess, answer) if g == a)
        max_len = max(len(guess), len(answer))
        
        return matching_chars / max_len if max_len > 0 else 0.0
    
    def _advance_round(self) -> bool:
        if not self.current_session:
            return True
        
        self.current_session.current_round_index += 1
        
        if self.current_session.is_complete:
            return True
        
        self._start_new_round()
        return False
    
    def skip_round(self) -> Tuple[str, bool]:
        if not self.current_session or not self.current_session.current_round:
            return "No active game!", True
        
        round_obj = self.current_session.current_round
        round_obj.completed = True
        round_obj.correct = False
        round_obj.time_taken = time.time() - round_obj.start_time
        
        answer = round_obj.foodimal.name
        game_over = self._advance_round()
        
        return f"Skipped! The answer was {answer}.", game_over
    
    def end_game(self) -> dict:
        if not self.current_session:
            return {}
        
        session = self.current_session
        player = session.player
        
        player.stats.games_played += 1
        player.stats.total_guesses += session.total_attempts
        player.stats.correct_guesses += session.correct_guesses
        player.stats.hints_used += sum(r.hints_used for r in session.rounds)
        player.stats.total_play_time += session.session_time
        
        if session.correct_guesses == session.total_rounds:
            player.stats.games_won += 1
            player.stats.perfect_rounds += 1
            player.stats.current_streak += 1
            player.stats.best_streak = max(player.stats.best_streak, player.stats.current_streak)
        else:
            player.stats.current_streak = 0
        
        for r in session.rounds:
            if r.correct and r.time_taken < player.stats.fastest_guess_time:
                player.stats.fastest_guess_time = r.time_taken
        
        leveled_up = player.add_xp(session.total_xp)
        player.add_coins(session.total_coins)
        
        if session.is_daily_challenge and session.correct_guesses >= session.total_rounds // 2:
            player.complete_daily_challenge()
        
        self._check_achievements(player, session)
        
        result = {
            'score': session.score,
            'correct': session.correct_guesses,
            'total': session.total_rounds,
            'xp_earned': session.total_xp,
            'coins_earned': session.total_coins,
            'time': session.session_time,
            'leveled_up': leveled_up,
            'new_level': player.level if leveled_up else None,
            'collected': [r.foodimal.id for r in session.rounds if r.correct],
            'is_perfect': session.correct_guesses == session.total_rounds
        }
        
        self.current_session = None
        return result
    
    def _check_achievements(self, player: Player, session: GameSession):
        achievements = []
        
        if player.stats.games_played == 1:
            achievements.append("First Steps - Play your first game!")
        
        if session.correct_guesses == session.total_rounds:
            achievements.append("Perfect Round - Get all guesses correct!")
        
        if player.stats.best_streak >= 5:
            achievements.append("On Fire - Get 5 correct in a row!")
        
        if player.stats.best_streak >= 10:
            achievements.append("Unstoppable - Get 10 correct in a row!")
        
        if len(player.collected_foodimals) >= 10:
            achievements.append("Collector - Collect 10 Foodimals!")
        
        if len(player.collected_foodimals) >= 25:
            achievements.append("Enthusiast - Collect 25 Foodimals!")
        
        if len(player.collected_foodimals) >= 50:
            achievements.append("Master Collector - Collect all 50 Foodimals!")
        
        if player.level >= 10:
            achievements.append("Rising Star - Reach level 10!")
        
        if player.level >= 25:
            achievements.append("Expert - Reach level 25!")
        
        if player.level >= 50:
            achievements.append("Legend - Reach level 50!")
        
        if player.stats.daily_challenges_completed >= 7:
            achievements.append("Dedicated - Complete 7 daily challenges!")
        
        if player.stats.daily_challenges_completed >= 30:
            achievements.append("Devoted - Complete 30 daily challenges!")
        
        for achievement in achievements:
            player.add_achievement(achievement)
    
    def get_daily_challenge_info(self, player: Player) -> dict:
        can_play = player.can_play_daily_challenge()
        
        return {
            'available': can_play,
            'streak': player.daily_challenge_streak,
            'completed_today': not can_play,
            'total_completed': player.stats.daily_challenges_completed,
            'bonus_xp': f"{int(self.DAILY_CHALLENGE_XP_BONUS * 100)}%",
            'bonus_coins': f"{int(self.DAILY_CHALLENGE_COIN_BONUS * 100)}%"
        }


game_service = GameService()
