import time
import sys
import random
from typing import List

from src.ui.display import Colors


class Animations:
    @staticmethod
    def typewriter(text: str, delay: float = 0.03):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()
    
    @staticmethod
    def rainbow_text(text: str, delay: float = 0.05):
        colors = [Colors.RED, Colors.YELLOW, Colors.GREEN, Colors.CYAN, Colors.BLUE, Colors.MAGENTA]
        for i, char in enumerate(text):
            color = colors[i % len(colors)]
            sys.stdout.write(f"{color}{char}{Colors.RESET}")
            sys.stdout.flush()
            time.sleep(delay)
        print()
    
    @staticmethod
    def sparkle_text(text: str, sparkle_count: int = 3):
        sparkles = ["✨", "⭐", "🌟", "💫"]
        for _ in range(sparkle_count):
            for sparkle in sparkles:
                sys.stdout.write(f"\r{sparkle} {text} {sparkle}")
                sys.stdout.flush()
                time.sleep(0.15)
        print()
    
    @staticmethod
    def countdown(seconds: int = 3):
        for i in range(seconds, 0, -1):
            print(f"\r{Colors.YELLOW}  {i}...  {Colors.RESET}", end="")
            sys.stdout.flush()
            time.sleep(1)
        print(f"\r{Colors.GREEN}  GO!  {Colors.RESET}")
        time.sleep(0.5)
    
    @staticmethod
    def celebration(message: str = "CONGRATULATIONS!"):
        frames = [
            "🎉 ✨ 🎊",
            "✨ 🎉 ✨",
            "🎊 ✨ 🎉",
            "✨ 🎊 ✨"
        ]
        
        for _ in range(3):
            for frame in frames:
                print(f"\r  {frame} {Colors.YELLOW}{Colors.BOLD}{message}{Colors.RESET} {frame}  ", end="")
                sys.stdout.flush()
                time.sleep(0.2)
        print()
    
    @staticmethod
    def level_up(new_level: int):
        print()
        border = "═" * 40
        
        frames = [
            f"{Colors.YELLOW}╔{border}╗{Colors.RESET}",
            f"{Colors.YELLOW}║{Colors.RESET}  🌟 LEVEL UP! 🌟  ".center(42) + f"{Colors.YELLOW}║{Colors.RESET}",
            f"{Colors.YELLOW}║{Colors.RESET}" + f"  You are now Level {new_level}!  ".center(40) + f"{Colors.YELLOW}║{Colors.RESET}",
            f"{Colors.YELLOW}╚{border}╝{Colors.RESET}"
        ]
        
        for _ in range(2):
            for i, frame in enumerate(frames):
                time.sleep(0.1)
                print(frame)
            time.sleep(0.3)
            if _ < 1:
                print("\033[4A", end="")
        
        print()
    
    @staticmethod
    def correct_answer():
        symbols = ["✓", "✔", "✅", "🎯"]
        colors = [Colors.GREEN, Colors.BRIGHT_GREEN, Colors.GREEN, Colors.BRIGHT_GREEN]
        
        for i in range(4):
            print(f"\r  {colors[i]}{symbols[i]} CORRECT! {symbols[i]}{Colors.RESET}  ", end="")
            sys.stdout.flush()
            time.sleep(0.15)
        print()
    
    @staticmethod
    def wrong_answer():
        print(f"\r  {Colors.RED}✗ Not quite... ✗{Colors.RESET}  ")
        time.sleep(0.3)
    
    @staticmethod
    def reveal_answer(answer: str):
        print(f"\n{Colors.CYAN}The answer was...{Colors.RESET}")
        time.sleep(0.5)
        
        revealed = ""
        for char in answer:
            revealed += char
            print(f"\r  {Colors.YELLOW}{Colors.BOLD}{revealed}{'_' * (len(answer) - len(revealed))}{Colors.RESET}  ", end="")
            sys.stdout.flush()
            time.sleep(0.1)
        print()
    
    @staticmethod
    def coin_collect(amount: int):
        print(f"  {Colors.YELLOW}💰 +{amount} coins!{Colors.RESET}")
        time.sleep(0.2)
    
    @staticmethod
    def xp_gain(amount: int):
        print(f"  {Colors.GREEN}⭐ +{amount} XP!{Colors.RESET}")
        time.sleep(0.2)
    
    @staticmethod
    def streak_fire(streak: int):
        if streak >= 3:
            flames = "🔥" * min(streak, 5)
            print(f"  {flames} {Colors.RED}STREAK x{streak}!{Colors.RESET} {flames}")
            time.sleep(0.3)
    
    @staticmethod
    def hint_reveal(hint: str, hint_number: int):
        print(f"\n{Colors.CYAN}💡 Hint #{hint_number}:{Colors.RESET}")
        time.sleep(0.3)
        
        words = hint.split()
        for i, word in enumerate(words):
            sys.stdout.write(word + " ")
            sys.stdout.flush()
            time.sleep(0.05)
        print()
    
    @staticmethod
    def game_intro():
        logo = r"""
    ███████╗ ██████╗  ██████╗ ██████╗ ██╗███╗   ███╗ █████╗ ██╗     ███████╗
    ██╔════╝██╔═══██╗██╔═══██╗██╔══██╗██║████╗ ████║██╔══██╗██║     ██╔════╝
    █████╗  ██║   ██║██║   ██║██║  ██║██║██╔████╔██║███████║██║     ███████╗
    ██╔══╝  ██║   ██║██║   ██║██║  ██║██║██║╚██╔╝██║██╔══██║██║     ╚════██║
    ██║     ╚██████╔╝╚██████╔╝██████╔╝██║██║ ╚═╝ ██║██║  ██║███████╗███████║
    ╚═╝      ╚═════╝  ╚═════╝ ╚═════╝ ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝
        """
        
        colors = [Colors.RED, Colors.YELLOW, Colors.GREEN, Colors.CYAN, Colors.BLUE, Colors.MAGENTA]
        lines = logo.strip().split('\n')
        
        for i, line in enumerate(lines):
            color = colors[i % len(colors)]
            print(f"{color}{line}{Colors.RESET}")
            time.sleep(0.1)
        
        print()
        Animations.typewriter("  🍕🐊 Where FOOD meets ANIMALS! 🐻🍔", 0.02)
        print()
        time.sleep(0.5)
    
    @staticmethod
    def game_over_screen(won: bool, score: int):
        if won:
            print(f"\n{Colors.GREEN}")
            print("  ╔═══════════════════════════════════╗")
            print("  ║      🏆 VICTORY! 🏆               ║")
            print(f"  ║      Final Score: {str(score).center(10)}     ║")
            print("  ╚═══════════════════════════════════╝")
            print(Colors.RESET)
        else:
            print(f"\n{Colors.YELLOW}")
            print("  ╔═══════════════════════════════════╗")
            print("  ║      📊 GAME COMPLETE 📊          ║")
            print(f"  ║      Final Score: {str(score).center(10)}     ║")
            print("  ╚═══════════════════════════════════╝")
            print(Colors.RESET)
    
    @staticmethod
    def daily_challenge_intro():
        print(f"\n{Colors.MAGENTA}{'═' * 50}{Colors.RESET}")
        Animations.rainbow_text("    ⚡ DAILY CHALLENGE ⚡")
        print(f"{Colors.MAGENTA}{'═' * 50}{Colors.RESET}")
        print(f"\n{Colors.CYAN}Complete today's challenge for bonus rewards!{Colors.RESET}")
        print(f"{Colors.YELLOW}• 2x XP on all correct answers{Colors.RESET}")
        print(f"{Colors.YELLOW}• 1.5x Coins earned{Colors.RESET}")
        print(f"{Colors.YELLOW}• Build your daily streak!{Colors.RESET}\n")
        time.sleep(1)
    
    @staticmethod
    def achievement_unlock(achievement: str):
        print(f"\n{Colors.YELLOW}{'═' * 50}{Colors.RESET}")
        print(f"{Colors.YELLOW}  🏆 ACHIEVEMENT UNLOCKED! 🏆{Colors.RESET}")
        print(f"{Colors.WHITE}  {achievement}{Colors.RESET}")
        print(f"{Colors.YELLOW}{'═' * 50}{Colors.RESET}\n")
        time.sleep(1)
    
    @staticmethod
    def foodimal_reveal(name: str, rarity_color: str):
        border = "═" * 40
        print(f"\n{rarity_color}╔{border}╗{Colors.RESET}")
        print(f"{rarity_color}║{Colors.RESET}" + f"  🐾 {name} 🐾  ".center(40) + f"{rarity_color}║{Colors.RESET}")
        print(f"{rarity_color}╚{border}╝{Colors.RESET}")


animations = Animations()
