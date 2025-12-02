

import sys
import time
from typing import Optional

from src.data.foodimals_db import get_all_foodimals, get_foodimals_by_rarity
from src.models.foodimal import Difficulty, Rarity
from src.models.player import Player
from src.services.database_service import db_service
from src.services.game_service import game_service
from src.ui.animations import animations
from src.ui.display import Colors, display


class FoodimalsGame:
    def __init__(self):
        self.current_player: Optional[Player] = None
        self.running = True
    
    def run(self):
        display.clear()
        animations.game_intro()
        
        while self.running:
            if not self.current_player:
                self.auth_menu()
            else:
                self.main_menu()
        
        print(f"\n{Colors.CYAN}Thanks for playing Foodimals! See you soon! 🐾🍕{Colors.RESET}\n")
    
    def auth_menu(self):
        display.print_box([
            "",
            "Welcome to FOODIMALS!",
            "",
            "The ultimate Food + Animals guessing game!",
            ""
        ], title="🎮 FOODIMALS 🎮", color=Colors.MAGENTA)
        
        options = ["Login", "Create Account", "Play as Guest", "Exit"]
        display.print_menu(options, title="Start Menu")
        
        choice = display.get_choice(len(options))
        
        if choice == 1:
            self.login()
        elif choice == 2:
            self.create_account()
        elif choice == 3:
            self.play_as_guest()
        elif choice == 4 or choice == 0:
            self.running = False
    
    def login(self):
        display.clear()
        display.print_box(["Enter your credentials to continue"], title="🔐 Login", color=Colors.BLUE)
        
        username = display.get_input("Username: ")
        if not username:
            return
        
        password = display.get_input("Password: ")
        if not password:
            return
        
        display.show_loading("Authenticating", 0.5)
        
        player = db_service.authenticate_player(username, password)
        
        if player:
            self.current_player = player
            display.print_success(f"Welcome back, {player.username}!")
            time.sleep(1)
        else:
            display.print_error("Invalid username or password.")
            display.press_enter()
    
    def create_account(self):
        display.clear()
        display.print_box([
            "Create your Foodimals account!",
            "Your progress will be saved automatically."
        ], title="📝 Create Account", color=Colors.GREEN)
        
        username = display.get_input("Choose a username: ")
        if not username or len(username) < 3:
            display.print_error("Username must be at least 3 characters.")
            display.press_enter()
            return
        
        if db_service.player_exists(username):
            display.print_error("Username already taken. Try another!")
            display.press_enter()
            return
        
        password = display.get_input("Choose a password: ")
        if not password or len(password) < 4:
            display.print_error("Password must be at least 4 characters.")
            display.press_enter()
            return
        
        display.show_loading("Creating account", 0.8)
        
        player = db_service.create_player(username, password)
        
        if player:
            self.current_player = player
            display.print_success(f"Account created! Welcome, {player.username}!")
            print(f"\n{Colors.YELLOW}🎁 You received 100 coins as a welcome bonus!{Colors.RESET}")
            time.sleep(1.5)
        else:
            display.print_error("Failed to create account. Please try again.")
            display.press_enter()
    
    def play_as_guest(self):
        guest_name = f"Guest_{int(time.time()) % 10000}"
        self.current_player = Player(username=guest_name)
        display.print_warning("Playing as guest. Progress won't be saved!")
        time.sleep(1)
    
    def main_menu(self):
        display.clear()
        
        assert self.current_player is not None
        player = self.current_player
        
        print(f"\n{Colors.CYAN}Welcome, {Colors.BOLD}{player.username}{Colors.RESET}!")
        display.show_xp_bar(player.xp, player.xp_for_next_level, player.level)
        print(f"{Colors.YELLOW}💰 Coins: {player.coins}{Colors.RESET}")
        print(f"{Colors.MAGENTA}🎖  Rank: {player.rank_title}{Colors.RESET}")
        print()
        
        daily_info = game_service.get_daily_challenge_info(player)
        if daily_info['available']:
            print(f"{Colors.BRIGHT_MAGENTA}⚡ Daily Challenge Available! (Streak: {daily_info['streak']}){Colors.RESET}\n")
        
        options = [
            "Play Game",
            "Daily Challenge" + (" ✓" if not daily_info['available'] else " ⚡"),
            "My Profile",
            "Collection",
            "Leaderboards",
            "Shop",
            "Achievements",
            "How to Play",
            "Logout"
        ]
        
        display.print_menu(options, title="Main Menu")
        choice = display.get_choice(len(options))
        
        if choice == 1:
            self.play_game()
        elif choice == 2:
            self.daily_challenge()
        elif choice == 3:
            self.show_profile()
        elif choice == 4:
            self.show_collection()
        elif choice == 5:
            self.show_leaderboards()
        elif choice == 6:
            self.show_shop()
        elif choice == 7:
            self.show_achievements()
        elif choice == 8:
            self.show_how_to_play()
        elif choice == 9 or choice == 0:
            self.logout()
    
    def play_game(self):
        display.clear()
        
        assert self.current_player is not None
        available = game_service.get_available_difficulties(self.current_player)
        
        display.print_box([
            "Choose your difficulty level!",
            "",
            f"Your level: {self.current_player.level}",
            ""
        ], title="🎯 Select Difficulty", color=Colors.CYAN)
        
        options = []
        for diff in Difficulty:
            if diff in available:
                options.append(f"{diff.value} (Unlocked)")
            else:
                options.append(f"{diff.value} (Requires Level {diff.unlock_level})")
        
        options.append("Back to Menu")
        display.print_menu(options, title="Difficulties")
        
        choice = display.get_choice(len(options))
        
        if choice == 0 or choice == len(options):
            return
        
        selected_diff = list(Difficulty)[choice - 1]
        
        if selected_diff not in available:
            display.print_error(f"Reach level {selected_diff.unlock_level} to unlock {selected_diff.value}!")
            display.press_enter()
            return
        
        self.start_game_session(selected_diff)
    
    def daily_challenge(self):
        assert self.current_player is not None
        if not self.current_player.can_play_daily_challenge():
            display.print_warning("You've already completed today's Daily Challenge!")
            display.print_info(f"Come back tomorrow! Current streak: {self.current_player.daily_challenge_streak}")
            display.press_enter()
            return
        
        display.clear()
        animations.daily_challenge_intro()
        
        if display.confirm("Ready to start the Daily Challenge?"):
            self.start_game_session(Difficulty.MEDIUM, is_daily=True)
    
    def start_game_session(self, difficulty: Difficulty, is_daily: bool = False):
        display.clear()
        
        assert self.current_player is not None
        print(f"\n{Colors.CYAN}Starting {'Daily Challenge' if is_daily else difficulty.value} game...{Colors.RESET}\n")
        animations.countdown(3)
        
        session = game_service.start_game(self.current_player, difficulty, is_daily)
        
        while not session.is_complete:
            self.play_round(session)
        
        self.show_game_results()
    
    def play_round(self, session):
        round_obj = session.current_round
        if not round_obj:
            return
        
        display.clear()
        
        print(f"\n{Colors.CYAN}Round {session.current_round_index + 1}/{session.total_rounds}{Colors.RESET}")
        print(f"{Colors.YELLOW}Score: {session.score} | Correct: {session.correct_guesses}{Colors.RESET}")
        display.print_line("─")
        
        foodimal = round_obj.foodimal
        
        print(f"\n{Colors.MAGENTA}🐾 Guess the Foodimal! 🐾{Colors.RESET}\n")
        print(f"Difficulty: {Colors.YELLOW}{foodimal.difficulty.value}{Colors.RESET}")
        print(f"Rarity: {display.rarity_color(foodimal.rarity)}{foodimal.rarity.value}{Colors.RESET}")
        print(f"\n{Colors.CYAN}Description:{Colors.RESET}")
        print(f"  {foodimal.description}")
        
        print(f"\n{Colors.DIM}Scrambled: {game_service.get_scrambled_name()}{Colors.RESET}")
        
        print(f"\n{Colors.DIM}Commands: [H]int, [S]kip, [Q]uit{Colors.RESET}")
        display.print_line("─")
        
        while not round_obj.completed:
            remaining = game_service.MAX_ATTEMPTS - round_obj.attempts
            hints_left = game_service.MAX_HINTS - round_obj.hints_used
            
            print(f"\n{Colors.DIM}Attempts: {remaining} | Hints: {hints_left}{Colors.RESET}")
            
            guess = display.get_input("Your guess: ")
            
            if not guess:
                continue
            
            if guess.lower() == 'h':
                if hints_left > 0:
                    hint, num = game_service.get_hint()
                    animations.hint_reveal(hint, num)
                else:
                    display.print_warning("No hints remaining!")
                continue
            
            if guess.lower() == 's':
                message, game_over = game_service.skip_round()
                display.print_info(message)
                time.sleep(1)
                return
            
            if guess.lower() == 'q':
                if display.confirm("Quit the game? Progress will be lost."):
                    session.current_round_index = session.total_rounds
                    return
                continue
            
            correct, message, game_over = game_service.make_guess(guess)
            
            if correct:
                animations.correct_answer()
                print(f"\n{Colors.GREEN}{message}{Colors.RESET}")
                animations.xp_gain(round_obj.xp_earned)
                animations.coin_collect(round_obj.coins_earned)
                
                if session.correct_guesses >= 2:
                    animations.streak_fire(session.correct_guesses)
                
                time.sleep(1)
            else:
                animations.wrong_answer()
                print(f"{Colors.YELLOW}{message}{Colors.RESET}")
                
                if round_obj.completed:
                    animations.reveal_answer(foodimal.name)
                    time.sleep(1)
    
    def show_game_results(self):
        results = game_service.end_game()
        
        if not results:
            return
        
        display.clear()
        
        assert self.current_player is not None
        is_perfect = results.get('is_perfect', False)
        animations.game_over_screen(is_perfect, results['score'])
        
        print(f"\n{Colors.CYAN}Game Summary:{Colors.RESET}")
        display.print_line("─")
        print(f"  Correct Answers: {results['correct']}/{results['total']}")
        print(f"  Time Played: {results['time']:.1f} seconds")
        print(f"  XP Earned: {Colors.GREEN}+{results['xp_earned']}{Colors.RESET}")
        print(f"  Coins Earned: {Colors.YELLOW}+{results['coins_earned']}{Colors.RESET}")
        
        if results.get('leveled_up'):
            animations.level_up(results['new_level'])
        
        player = self.current_player
        if not player.username.startswith("Guest_"):
            db_service.save_player(player)
            db_service.update_leaderboard(player.username, "high_score", results['score'])
            db_service.update_leaderboard(player.username, "total_xp", player.xp + (player.level - 1) * 100)
        
        display.press_enter()
    
    def show_profile(self):
        display.clear()
        assert self.current_player is not None
        print(self.current_player.display_profile())
        display.press_enter()
    
    def show_collection(self):
        display.clear()
        
        assert self.current_player is not None
        player = self.current_player
        all_foodimals = get_all_foodimals()
        collected = player.collected_foodimals
        
        display.print_box([
            f"Collected: {len(collected)}/{len(all_foodimals)} Foodimals",
            f"Completion: {len(collected)/len(all_foodimals)*100:.1f}%"
        ], title="🐾 My Collection 🐾", color=Colors.MAGENTA)
        
        for rarity in Rarity:
            rarity_foodimals = get_foodimals_by_rarity(rarity)
            collected_rarity = [f for f in rarity_foodimals if f.id in collected]
            
            color = display.rarity_color(rarity)
            print(f"\n{color}━━━ {rarity.value} ({len(collected_rarity)}/{len(rarity_foodimals)}) ━━━{Colors.RESET}")
            
            for f in rarity_foodimals:
                if f.id in collected:
                    print(f"  {color}✓ {f.name}{Colors.RESET}")
                else:
                    print(f"  {Colors.DIM}? ? ? ? ?{Colors.RESET}")
        
        display.press_enter()
    
    def show_leaderboards(self):
        display.clear()
        
        assert self.current_player is not None
        display.print_box(["Global Rankings"], title="🏆 Leaderboards 🏆", color=Colors.YELLOW)
        
        print(f"\n{Colors.CYAN}━━━ High Scores ━━━{Colors.RESET}")
        high_scores = db_service.get_leaderboard("high_score", 10)
        
        if high_scores:
            for i, entry in enumerate(high_scores, 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
                highlight = Colors.YELLOW if entry['username'] == self.current_player.username else ""
                print(f"  {medal} {highlight}{entry['username']}: {entry['score']}{Colors.RESET}")
        else:
            print(f"  {Colors.DIM}No scores yet. Be the first!{Colors.RESET}")
        
        player_rank = db_service.get_player_rank(self.current_player.username, "high_score")
        if player_rank > 0:
            print(f"\n{Colors.GREEN}Your Rank: #{player_rank}{Colors.RESET}")
        
        print(f"\n{Colors.CYAN}━━━ Total XP ━━━{Colors.RESET}")
        xp_scores = db_service.get_leaderboard("total_xp", 10)
        
        if xp_scores:
            for i, entry in enumerate(xp_scores, 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
                highlight = Colors.YELLOW if entry['username'] == self.current_player.username else ""
                print(f"  {medal} {highlight}{entry['username']}: {entry['score']} XP{Colors.RESET}")
        else:
            print(f"  {Colors.DIM}No scores yet!{Colors.RESET}")
        
        display.press_enter()
    
    def show_shop(self):
        display.clear()
        
        assert self.current_player is not None
        player = self.current_player
        
        display.print_box([
            f"Your Coins: {player.coins} 💰",
            "",
            "Unlock exclusive Foodimals!"
        ], title="🛒 Foodimal Shop 🛒", color=Colors.YELLOW)
        
        all_foodimals = get_all_foodimals()
        locked = [f for f in all_foodimals if f.unlock_cost > 0 and f.id not in player.unlocked_foodimals]
        
        if not locked:
            print(f"\n{Colors.GREEN}You've unlocked all purchasable Foodimals!{Colors.RESET}")
            display.press_enter()
            return
        
        print(f"\n{Colors.CYAN}Available for Purchase:{Colors.RESET}\n")
        
        for i, f in enumerate(locked[:10], 1):
            color = display.rarity_color(f.rarity)
            affordable = "✓" if player.coins >= f.unlock_cost else "✗"
            print(f"  [{i}] {color}{f.name}{Colors.RESET} - {f.unlock_cost} coins [{affordable}]")
            print(f"      {Colors.DIM}{f.rarity.value} | {f.difficulty.value}{Colors.RESET}")
        
        print("\n  [0] Back to Menu")
        
        choice = display.get_choice(len(locked[:10]))
        
        if choice == 0:
            return
        
        selected = locked[choice - 1]
        
        if player.coins < selected.unlock_cost:
            display.print_error(f"Not enough coins! Need {selected.unlock_cost - player.coins} more.")
        elif display.confirm(f"Buy {selected.name} for {selected.unlock_cost} coins?"):
            if player.unlock_foodimal(selected.id, selected.unlock_cost):
                display.print_success(f"You unlocked {selected.name}!")
                if not player.username.startswith("Guest_"):
                    db_service.save_player(player)
            else:
                display.print_error("Purchase failed!")
        
        display.press_enter()
    
    def show_achievements(self):
        display.clear()
        
        assert self.current_player is not None
        player = self.current_player
        
        display.print_box([
            f"Unlocked: {len(player.achievements)} achievements"
        ], title="🏆 Achievements 🏆", color=Colors.YELLOW)
        
        all_achievements = [
            "First Steps - Play your first game!",
            "Perfect Round - Get all guesses correct!",
            "On Fire - Get 5 correct in a row!",
            "Unstoppable - Get 10 correct in a row!",
            "Collector - Collect 10 Foodimals!",
            "Enthusiast - Collect 25 Foodimals!",
            "Master Collector - Collect all 50 Foodimals!",
            "Rising Star - Reach level 10!",
            "Expert - Reach level 25!",
            "Legend - Reach level 50!",
            "Dedicated - Complete 7 daily challenges!",
            "Devoted - Complete 30 daily challenges!"
        ]
        
        print()
        for achievement in all_achievements:
            if achievement in player.achievements:
                print(f"  {Colors.GREEN}✓ {achievement}{Colors.RESET}")
            else:
                print(f"  {Colors.DIM}○ {achievement}{Colors.RESET}")
        
        display.press_enter()
    
    def show_how_to_play(self):
        display.clear()
        
        rules = [
            "",
            "🎯 OBJECTIVE:",
            "   Guess the name of the Foodimal from clues!",
            "",
            "🎮 HOW TO PLAY:",
            "   1. Read the description and see the scrambled name",
            "   2. Type your guess and press Enter",
            "   3. Use hints if you're stuck (costs XP bonus!)",
            "   4. Try to guess before running out of attempts",
            "",
            "💡 TIPS:",
            "   • Foodimals are Food + Animal mashups",
            "   • Look for wordplay and puns",
            "   • The scrambled letters are the actual name",
            "",
            "🏆 SCORING:",
            "   • Correct guess = XP + Coins",
            "   • Using hints reduces rewards",
            "   • Speed bonus for fast answers",
            "   • Streaks give bonus points",
            "",
            "⚡ DAILY CHALLENGES:",
            "   • Complete for 2x XP and 1.5x Coins",
            "   • Build streaks for extra rewards",
            "",
            "🎖 RANKS:",
            "   Level up to unlock new difficulties!",
            "   • Easy: Level 1+",
            "   • Medium: Level 5+",
            "   • Hard: Level 10+",
            "   • Legendary: Level 20+",
            ""
        ]
        
        display.print_box(rules, title="📖 How to Play", color=Colors.CYAN)
        display.press_enter()
    
    def logout(self):
        assert self.current_player is not None
        if not self.current_player.username.startswith("Guest_"):
            db_service.save_player(self.current_player)
            display.print_success("Progress saved!")
        
        self.current_player = None
        time.sleep(0.5)


def main():
    try:
        game = FoodimalsGame()
        game.run()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.CYAN}Thanks for playing Foodimals! Goodbye! 🐾{Colors.RESET}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}An error occurred: {e}{Colors.RESET}")
        raise


if __name__ == "__main__":
    main()
