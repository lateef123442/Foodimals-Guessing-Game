import os
import sys
import time
from typing import List, Optional, Union

from src.models.foodimal import Rarity


class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"
    
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"


class Display:
    TERMINAL_WIDTH = 60
    
    @staticmethod
    def clear():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_slow(text: str, delay: float = 0.02):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()
    
    @staticmethod
    def print_center(text: str, width: Optional[int] = None):
        w = width if width is not None else Display.TERMINAL_WIDTH
        print(text.center(w))
    
    @staticmethod
    def print_line(char: str = "═", length: Optional[int] = None):
        line_len = length if length is not None else Display.TERMINAL_WIDTH
        print(char * line_len)
    
    @staticmethod
    def print_box(lines: List[str], title: str = "", color: str = Colors.CYAN):
        width = Display.TERMINAL_WIDTH
        content_width = width - 4
        
        print(f"{color}╔{'═' * (width - 2)}╗{Colors.RESET}")
        
        if title:
            title_line = f" {title} ".center(width - 2, '─')
            print(f"{color}║{Colors.RESET}{title_line}{color}║{Colors.RESET}")
            print(f"{color}╠{'═' * (width - 2)}╣{Colors.RESET}")
        
        for line in lines:
            if len(line) > content_width:
                line = line[:content_width - 3] + "..."
            padded = f" {line}".ljust(width - 3)
            print(f"{color}║{Colors.RESET}{padded}{color}║{Colors.RESET}")
        
        print(f"{color}╚{'═' * (width - 2)}╝{Colors.RESET}")
    
    @staticmethod
    def print_menu(options: List[str], title: str = "Menu"):
        Display.print_box(
            [f"  [{i}] {opt}" for i, opt in enumerate(options, 1)],
            title=title,
            color=Colors.BLUE
        )
    
    @staticmethod
    def print_success(message: str):
        print(f"\n{Colors.GREEN}✓ {message}{Colors.RESET}\n")
    
    @staticmethod
    def print_error(message: str):
        print(f"\n{Colors.RED}✗ {message}{Colors.RESET}\n")
    
    @staticmethod
    def print_warning(message: str):
        print(f"\n{Colors.YELLOW}⚠ {message}{Colors.RESET}\n")
    
    @staticmethod
    def print_info(message: str):
        print(f"\n{Colors.CYAN}ℹ {message}{Colors.RESET}\n")
    
    @staticmethod
    def get_input(prompt: str = "> ") -> str:
        try:
            return input(f"{Colors.BRIGHT_CYAN}{prompt}{Colors.RESET}").strip()
        except (EOFError, KeyboardInterrupt):
            return ""
    
    @staticmethod
    def get_choice(max_choice: int, prompt: str = "Enter choice: ") -> int:
        while True:
            try:
                choice = Display.get_input(prompt)
                if choice.lower() in ['q', 'quit', 'exit', 'back']:
                    return 0
                num = int(choice)
                if 1 <= num <= max_choice:
                    return num
                Display.print_error(f"Please enter a number between 1 and {max_choice}")
            except ValueError:
                Display.print_error("Please enter a valid number")
    
    @staticmethod
    def confirm(prompt: str = "Are you sure?") -> bool:
        response = Display.get_input(f"{prompt} (y/n): ").lower()
        return response in ['y', 'yes']
    
    @staticmethod
    def press_enter():
        Display.get_input("\n[Press Enter to continue]")
    
    @staticmethod
    def show_loading(message: str = "Loading", duration: float = 1.0):
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        end_time = time.time() + duration
        i = 0
        while time.time() < end_time:
            sys.stdout.write(f"\r{Colors.CYAN}{frames[i % len(frames)]} {message}...{Colors.RESET}")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
        sys.stdout.write("\r" + " " * 50 + "\r")
        sys.stdout.flush()
    
    @staticmethod
    def show_progress_bar(current: int, total: int, label: str = "", width: int = 30):
        percent = current / total if total > 0 else 0
        filled = int(width * percent)
        bar = "█" * filled + "░" * (width - filled)
        
        color = Colors.GREEN if percent >= 0.8 else Colors.YELLOW if percent >= 0.5 else Colors.RED
        
        print(f"\r{label} [{color}{bar}{Colors.RESET}] {current}/{total} ({percent*100:.1f}%)", end="")
        
        if current >= total:
            print()
    
    @staticmethod
    def show_xp_bar(current_xp: int, xp_needed: int, level: int):
        width = 25
        percent = min(1.0, current_xp / xp_needed) if xp_needed > 0 else 0
        filled = int(width * percent)
        bar = "█" * filled + "░" * (width - filled)
        
        print(f"{Colors.YELLOW}⭐ Level {level}{Colors.RESET} [{Colors.GREEN}{bar}{Colors.RESET}] {current_xp}/{xp_needed} XP")
    
    @staticmethod
    def rarity_color(rarity: Rarity) -> str:
        colors = {
            Rarity.COMMON: Colors.WHITE,
            Rarity.UNCOMMON: Colors.GREEN,
            Rarity.RARE: Colors.BLUE,
            Rarity.EPIC: Colors.MAGENTA,
            Rarity.LEGENDARY: Colors.YELLOW
        }
        return colors.get(rarity, Colors.WHITE)
    
    @staticmethod
    def print_rarity_text(text: str, rarity: Rarity):
        color = Display.rarity_color(rarity)
        print(f"{color}{text}{Colors.RESET}")


display = Display()
