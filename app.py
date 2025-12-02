from flask import Flask, render_template, request, jsonify, session
import random
import time
from datetime import datetime, date
import json
import os

from src.models.foodimal import Difficulty, Rarity
from src.models.player import Player
from src.services.database_service import db_service
from src.data.foodimals_db import (
    get_all_foodimals, get_foodimals_by_difficulty,
    get_random_foodimal, get_foodimal_by_id, get_foodimals_by_rarity
)

app = Flask(__name__)
app.secret_key = os.urandom(24)

game_sessions = {}


def get_session_id():
    if 'session_id' not in session:
        session['session_id'] = str(random.randint(100000, 999999))
    return session['session_id']


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    
    if len(username) < 3:
        return jsonify({'success': False, 'error': 'Username must be at least 3 characters'})
    
    if len(password) < 4:
        return jsonify({'success': False, 'error': 'Password must be at least 4 characters'})
    
    if db_service.player_exists(username):
        return jsonify({'success': False, 'error': 'Username already taken'})
    
    player = db_service.create_player(username, password)
    if player:
        session['username'] = username
        return jsonify({
            'success': True,
            'player': player_to_dict(player)
        })
    
    return jsonify({'success': False, 'error': 'Failed to create account'})


@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    
    player = db_service.authenticate_player(username, password)
    if player:
        session['username'] = username
        return jsonify({
            'success': True,
            'player': player_to_dict(player)
        })
    
    return jsonify({'success': False, 'error': 'Invalid username or password'})


@app.route('/api/guest', methods=['POST'])
def play_as_guest():
    guest_name = f"Guest_{int(time.time()) % 10000}"
    player = Player(username=guest_name)
    session['username'] = guest_name
    session['is_guest'] = True
    
    game_sessions[guest_name] = {'player': player}
    
    return jsonify({
        'success': True,
        'player': player_to_dict(player)
    })


@app.route('/api/player')
def get_player():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    if session.get('is_guest'):
        if username in game_sessions:
            player = game_sessions[username]['player']
            return jsonify({'success': True, 'player': player_to_dict(player)})
        return jsonify({'success': False, 'error': 'Session expired'})
    
    player = db_service.get_player(username)
    if player:
        return jsonify({'success': True, 'player': player_to_dict(player)})
    
    return jsonify({'success': False, 'error': 'Player not found'})


@app.route('/api/logout', methods=['POST'])
def logout():
    username = session.get('username')
    if username and username in game_sessions:
        del game_sessions[username]
    session.clear()
    return jsonify({'success': True})


@app.route('/api/start_game', methods=['POST'])
def start_game():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    data = request.json
    difficulty = data.get('difficulty', 'Easy')
    is_daily = data.get('is_daily', False)
    
    diff_map = {
        'Easy': Difficulty.EASY,
        'Medium': Difficulty.MEDIUM,
        'Hard': Difficulty.HARD,
        'Legendary': Difficulty.LEGENDARY
    }
    
    diff = diff_map.get(difficulty, Difficulty.EASY)
    
    if session.get('is_guest'):
        player = game_sessions.get(username, {}).get('player')
        if not player:
            player = Player(username=username)
    else:
        player = db_service.get_player(username)
    
    if not player:
        return jsonify({'success': False, 'error': 'Player not found'})
    
    if player.level < diff.unlock_level:
        return jsonify({
            'success': False,
            'error': f'Reach level {diff.unlock_level} to unlock {difficulty}'
        })
    
    total_rounds = 10 if is_daily else 5
    
    game_session = {
        'player': player,
        'difficulty': diff,
        'is_daily': is_daily,
        'current_round': 0,
        'total_rounds': total_rounds,
        'correct_guesses': 0,
        'total_xp': 0,
        'total_coins': 0,
        'used_ids': [],
        'start_time': time.time(),
        'current_foodimal': None,
        'hints_used': 0,
        'attempts': 0,
        'round_start': time.time()
    }
    
    game_sessions[username] = game_session
    
    return start_new_round(username)


def start_new_round(username):
    gs = game_sessions.get(username)
    if not gs:
        return jsonify({'success': False, 'error': 'No game session'})
    
    if gs['current_round'] >= gs['total_rounds']:
        return end_game(username)
    
    foodimal = get_random_foodimal(
        difficulty=gs['difficulty'],
        exclude_ids=gs['used_ids']
    )
    
    gs['used_ids'].append(foodimal.id)
    gs['current_foodimal'] = foodimal
    gs['hints_used'] = 0
    gs['attempts'] = 0
    gs['round_start'] = time.time()
    gs['current_round'] += 1
    
    scrambled = list(foodimal.name.lower())
    random.shuffle(scrambled)
    
    return jsonify({
        'success': True,
        'round': gs['current_round'],
        'total_rounds': gs['total_rounds'],
        'description': foodimal.description,
        'scrambled': ''.join(scrambled),
        'rarity': foodimal.rarity.value,
        'difficulty': foodimal.difficulty.value,
        'score': gs['correct_guesses'] * 100,
        'correct_guesses': gs['correct_guesses'],
        'name_length': len(foodimal.name)
    })


@app.route('/api/guess', methods=['POST'])
def make_guess():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    gs = game_sessions.get(username)
    if not gs or not gs.get('current_foodimal'):
        return jsonify({'success': False, 'error': 'No active game'})
    
    data = request.json
    guess = data.get('guess', '').strip().lower()
    
    foodimal = gs['current_foodimal']
    correct_name = foodimal.name.lower()
    
    gs['attempts'] += 1
    
    if guess == correct_name:
        time_taken = time.time() - gs['round_start']
        time_bonus = max(0.5, min(2.0, 30 / max(1, time_taken)))
        
        base_xp = foodimal.difficulty.base_xp
        rarity_mult = foodimal.rarity.xp_multiplier
        hint_penalty = max(0.5, 1 - (gs['hints_used'] * 0.15))
        
        xp_earned = int(base_xp * rarity_mult * hint_penalty * time_bonus)
        coins_earned = int(foodimal.rarity.coin_reward * max(0.5, 1 - (gs['hints_used'] * 0.1)))
        
        if gs['is_daily']:
            xp_earned = int(xp_earned * 2)
            coins_earned = int(coins_earned * 1.5)
        
        gs['correct_guesses'] += 1
        gs['total_xp'] += xp_earned
        gs['total_coins'] += coins_earned
        
        player = gs['player']
        player.collect_foodimal(foodimal.id)
        
        return jsonify({
            'success': True,
            'correct': True,
            'answer': foodimal.name,
            'fun_fact': foodimal.fun_fact,
            'xp_earned': xp_earned,
            'coins_earned': coins_earned,
            'game_over': gs['current_round'] >= gs['total_rounds']
        })
    
    if gs['attempts'] >= 5:
        return jsonify({
            'success': True,
            'correct': False,
            'out_of_attempts': True,
            'answer': foodimal.name,
            'fun_fact': foodimal.fun_fact,
            'game_over': gs['current_round'] >= gs['total_rounds']
        })
    
    closeness = sum(1 for g, a in zip(guess, correct_name) if g == a) / max(len(guess), len(correct_name)) if guess else 0
    
    hint_msg = "Very close!" if closeness > 0.7 else "Getting warmer..." if closeness > 0.5 else "Not quite..."
    
    return jsonify({
        'success': True,
        'correct': False,
        'hint': hint_msg,
        'attempts_left': 5 - gs['attempts']
    })


@app.route('/api/hint', methods=['POST'])
def get_hint():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    gs = game_sessions.get(username)
    if not gs or not gs.get('current_foodimal'):
        return jsonify({'success': False, 'error': 'No active game'})
    
    if gs['hints_used'] >= 3:
        return jsonify({'success': False, 'error': 'No hints remaining'})
    
    foodimal = gs['current_foodimal']
    hint = foodimal.get_hint(gs['hints_used'])
    gs['hints_used'] += 1
    
    return jsonify({
        'success': True,
        'hint': hint,
        'hints_remaining': 3 - gs['hints_used']
    })


@app.route('/api/skip', methods=['POST'])
def skip_round():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    gs = game_sessions.get(username)
    if not gs or not gs.get('current_foodimal'):
        return jsonify({'success': False, 'error': 'No active game'})
    
    answer = gs['current_foodimal'].name
    
    return jsonify({
        'success': True,
        'answer': answer,
        'game_over': gs['current_round'] >= gs['total_rounds']
    })


@app.route('/api/next_round', methods=['POST'])
def next_round():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    return start_new_round(username)


@app.route('/api/end_game', methods=['POST'])
def end_game_route():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    return end_game(username)


def end_game(username):
    gs = game_sessions.get(username)
    if not gs:
        return jsonify({'success': False, 'error': 'No game session'})
    
    player = gs['player']
    
    player.stats.games_played += 1
    player.stats.correct_guesses += gs['correct_guesses']
    
    if gs['correct_guesses'] == gs['total_rounds']:
        player.stats.games_won += 1
        player.stats.perfect_rounds += 1
        player.stats.current_streak += 1
        player.stats.best_streak = max(player.stats.best_streak, player.stats.current_streak)
    else:
        player.stats.current_streak = 0
    
    leveled_up = player.add_xp(gs['total_xp'])
    player.add_coins(gs['total_coins'])
    
    if gs['is_daily'] and gs['correct_guesses'] >= gs['total_rounds'] // 2:
        player.complete_daily_challenge()
    
    score = gs['correct_guesses'] * 100 + int((300 - (time.time() - gs['start_time'])) / 10)
    
    if not session.get('is_guest'):
        db_service.save_player(player)
        db_service.update_leaderboard(username, "high_score", score)
        db_service.update_leaderboard(username, "total_xp", player.xp + (player.level - 1) * 100)
    
    result = {
        'success': True,
        'score': score,
        'correct': gs['correct_guesses'],
        'total': gs['total_rounds'],
        'xp_earned': gs['total_xp'],
        'coins_earned': gs['total_coins'],
        'leveled_up': leveled_up,
        'new_level': player.level,
        'is_perfect': gs['correct_guesses'] == gs['total_rounds'],
        'player': player_to_dict(player)
    }
    
    gs['current_foodimal'] = None
    
    return jsonify(result)


@app.route('/api/collection')
def get_collection():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    if session.get('is_guest'):
        player = game_sessions.get(username, {}).get('player')
    else:
        player = db_service.get_player(username)
    
    if not player:
        return jsonify({'success': False, 'error': 'Player not found'})
    
    all_foodimals = get_all_foodimals()
    collection = []
    
    for f in all_foodimals:
        collection.append({
            'id': f.id,
            'name': f.name if f.id in player.collected_foodimals else '???',
            'collected': f.id in player.collected_foodimals,
            'rarity': f.rarity.value,
            'description': f.description if f.id in player.collected_foodimals else 'Not discovered yet...'
        })
    
    return jsonify({
        'success': True,
        'collection': collection,
        'collected_count': len(player.collected_foodimals),
        'total_count': len(all_foodimals)
    })


@app.route('/api/leaderboard')
def get_leaderboard():
    high_scores = db_service.get_leaderboard("high_score", 10)
    xp_scores = db_service.get_leaderboard("total_xp", 10)
    
    username = session.get('username', '')
    
    return jsonify({
        'success': True,
        'high_scores': high_scores,
        'xp_scores': xp_scores,
        'current_user': username
    })


@app.route('/api/shop')
def get_shop():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    if session.get('is_guest'):
        player = game_sessions.get(username, {}).get('player')
    else:
        player = db_service.get_player(username)
    
    if not player:
        return jsonify({'success': False, 'error': 'Player not found'})
    
    all_foodimals = get_all_foodimals()
    shop_items = []
    
    for f in all_foodimals:
        if f.unlock_cost > 0 and f.id not in player.unlocked_foodimals:
            shop_items.append({
                'id': f.id,
                'name': f.name,
                'cost': f.unlock_cost,
                'rarity': f.rarity.value,
                'difficulty': f.difficulty.value,
                'affordable': player.coins >= f.unlock_cost
            })
    
    return jsonify({
        'success': True,
        'items': shop_items,
        'coins': player.coins
    })


@app.route('/api/buy', methods=['POST'])
def buy_item():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    if session.get('is_guest'):
        player = game_sessions.get(username, {}).get('player')
    else:
        player = db_service.get_player(username)
    
    if not player:
        return jsonify({'success': False, 'error': 'Player not found'})
    
    data = request.json
    item_id = data.get('id')
    
    foodimal = get_foodimal_by_id(item_id)
    if not foodimal:
        return jsonify({'success': False, 'error': 'Item not found'})
    
    if player.coins < foodimal.unlock_cost:
        return jsonify({'success': False, 'error': 'Not enough coins'})
    
    if player.unlock_foodimal(item_id, foodimal.unlock_cost):
        if not session.get('is_guest'):
            db_service.save_player(player)
        return jsonify({
            'success': True,
            'coins': player.coins,
            'message': f'Unlocked {foodimal.name}!'
        })
    
    return jsonify({'success': False, 'error': 'Purchase failed'})


@app.route('/api/achievements')
def get_achievements():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    if session.get('is_guest'):
        player = game_sessions.get(username, {}).get('player')
    else:
        player = db_service.get_player(username)
    
    if not player:
        return jsonify({'success': False, 'error': 'Player not found'})
    
    all_achievements = [
        {"name": "First Steps", "desc": "Play your first game!", "icon": "🎮"},
        {"name": "Perfect Round", "desc": "Get all guesses correct!", "icon": "⭐"},
        {"name": "On Fire", "desc": "Get 5 correct in a row!", "icon": "🔥"},
        {"name": "Unstoppable", "desc": "Get 10 correct in a row!", "icon": "💪"},
        {"name": "Collector", "desc": "Collect 10 Foodimals!", "icon": "📦"},
        {"name": "Enthusiast", "desc": "Collect 25 Foodimals!", "icon": "🎯"},
        {"name": "Master Collector", "desc": "Collect all 50 Foodimals!", "icon": "👑"},
        {"name": "Rising Star", "desc": "Reach level 10!", "icon": "⭐"},
        {"name": "Expert", "desc": "Reach level 25!", "icon": "🏆"},
        {"name": "Legend", "desc": "Reach level 50!", "icon": "🌟"},
        {"name": "Dedicated", "desc": "Complete 7 daily challenges!", "icon": "📅"},
        {"name": "Devoted", "desc": "Complete 30 daily challenges!", "icon": "💎"}
    ]
    
    achievements = []
    for ach in all_achievements:
        full_name = f"{ach['name']} - {ach['desc']}"
        achievements.append({
            'name': ach['name'],
            'description': ach['desc'],
            'icon': ach['icon'],
            'unlocked': full_name in player.achievements
        })
    
    return jsonify({
        'success': True,
        'achievements': achievements,
        'unlocked_count': len(player.achievements)
    })


@app.route('/api/daily_status')
def daily_status():
    username = session.get('username')
    if not username:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    if session.get('is_guest'):
        player = game_sessions.get(username, {}).get('player')
    else:
        player = db_service.get_player(username)
    
    if not player:
        return jsonify({'success': False, 'error': 'Player not found'})
    
    return jsonify({
        'success': True,
        'available': player.can_play_daily_challenge(),
        'streak': player.daily_challenge_streak
    })


def player_to_dict(player):
    return {
        'username': player.username,
        'level': player.level,
        'xp': player.xp,
        'xp_for_next_level': player.xp_for_next_level,
        'coins': player.coins,
        'rank_title': player.rank_title,
        'games_played': player.stats.games_played,
        'win_rate': round(player.stats.win_rate, 1),
        'accuracy': round(player.stats.accuracy, 1),
        'best_streak': player.stats.best_streak,
        'collected_count': len(player.collected_foodimals),
        'daily_streak': player.daily_challenge_streak
    }


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
