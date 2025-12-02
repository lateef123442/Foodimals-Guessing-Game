import sqlite3
import json
from pathlib import Path
from typing import Optional, List, Dict
from contextlib import contextmanager

from src.models.player import Player, PlayerStats


class DatabaseService:
    def __init__(self, db_path: str = "foodimals_game.db"):
        self.db_path = db_path
        self._init_database()
    
    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def _init_database(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS players (
                    username TEXT PRIMARY KEY,
                    password_hash TEXT NOT NULL,
                    xp INTEGER DEFAULT 0,
                    coins INTEGER DEFAULT 100,
                    level INTEGER DEFAULT 1,
                    stats TEXT DEFAULT '{}',
                    unlocked_foodimals TEXT DEFAULT '[]',
                    collected_foodimals TEXT DEFAULT '[]',
                    achievements TEXT DEFAULT '[]',
                    last_daily_challenge TEXT,
                    daily_challenge_streak INTEGER DEFAULT 0,
                    created_at TEXT,
                    last_login TEXT
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS leaderboard (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    score_type TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    achieved_at TEXT NOT NULL,
                    FOREIGN KEY (username) REFERENCES players(username)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS game_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    difficulty TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    correct_guesses INTEGER NOT NULL,
                    total_guesses INTEGER NOT NULL,
                    time_played REAL NOT NULL,
                    played_at TEXT NOT NULL,
                    FOREIGN KEY (username) REFERENCES players(username)
                )
            ''')
            
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_leaderboard_score 
                ON leaderboard(score_type, score DESC)
            ''')
    
    def create_player(self, username: str, password: str) -> Optional[Player]:
        player = Player(username=username)
        player.set_password(password)
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO players (
                        username, password_hash, xp, coins, level, stats,
                        unlocked_foodimals, collected_foodimals, achievements,
                        last_daily_challenge, daily_challenge_streak,
                        created_at, last_login
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    player.username,
                    player.password_hash,
                    player.xp,
                    player.coins,
                    player.level,
                    json.dumps(player.stats.to_dict()),
                    json.dumps(list(player.unlocked_foodimals)),
                    json.dumps(list(player.collected_foodimals)),
                    json.dumps(player.achievements),
                    player.last_daily_challenge,
                    player.daily_challenge_streak,
                    player.created_at,
                    player.last_login
                ))
                return player
        except sqlite3.IntegrityError:
            return None
    
    def get_player(self, username: str) -> Optional[Player]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM players WHERE username = ?', (username,))
            row = cursor.fetchone()
            
            if row:
                return self._row_to_player(row)
            return None
    
    def authenticate_player(self, username: str, password: str) -> Optional[Player]:
        player = self.get_player(username)
        if player and player.verify_password(password):
            player.update_login()
            self.save_player(player)
            return player
        return None
    
    def save_player(self, player: Player) -> bool:
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    UPDATE players SET
                        xp = ?, coins = ?, level = ?, stats = ?,
                        unlocked_foodimals = ?, collected_foodimals = ?,
                        achievements = ?, last_daily_challenge = ?,
                        daily_challenge_streak = ?, last_login = ?
                    WHERE username = ?
                ''', (
                    player.xp,
                    player.coins,
                    player.level,
                    json.dumps(player.stats.to_dict()),
                    json.dumps(list(player.unlocked_foodimals)),
                    json.dumps(list(player.collected_foodimals)),
                    json.dumps(player.achievements),
                    player.last_daily_challenge,
                    player.daily_challenge_streak,
                    player.last_login,
                    player.username
                ))
                return True
        except Exception:
            return False
    
    def _row_to_player(self, row: sqlite3.Row) -> Player:
        stats_data = json.loads(row['stats'] or '{}')
        stats = PlayerStats.from_dict(stats_data)
        
        return Player(
            username=row['username'],
            password_hash=row['password_hash'],
            xp=row['xp'],
            coins=row['coins'],
            level=row['level'],
            stats=stats,
            unlocked_foodimals=set(json.loads(row['unlocked_foodimals'] or '[]')),
            collected_foodimals=set(json.loads(row['collected_foodimals'] or '[]')),
            achievements=json.loads(row['achievements'] or '[]'),
            last_daily_challenge=row['last_daily_challenge'],
            daily_challenge_streak=row['daily_challenge_streak'],
            created_at=row['created_at'],
            last_login=row['last_login']
        )
    
    def save_game_session(self, username: str, difficulty: str, score: int,
                          correct: int, total: int, time_played: float):
        from datetime import datetime
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO game_sessions 
                (username, difficulty, score, correct_guesses, total_guesses, time_played, played_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (username, difficulty, score, correct, total, time_played, datetime.now().isoformat()))
    
    def update_leaderboard(self, username: str, score_type: str, score: int):
        from datetime import datetime
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT score FROM leaderboard 
                WHERE username = ? AND score_type = ?
                ORDER BY score DESC LIMIT 1
            ''', (username, score_type))
            
            existing = cursor.fetchone()
            
            if not existing or score > existing['score']:
                cursor.execute('''
                    INSERT INTO leaderboard (username, score_type, score, achieved_at)
                    VALUES (?, ?, ?, ?)
                ''', (username, score_type, score, datetime.now().isoformat()))
    
    def get_leaderboard(self, score_type: str, limit: int = 10) -> List[Dict]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT username, MAX(score) as score, achieved_at
                FROM leaderboard
                WHERE score_type = ?
                GROUP BY username
                ORDER BY score DESC
                LIMIT ?
            ''', (score_type, limit))
            
            return [dict(row) for row in cursor.fetchall()]
    
    def get_player_rank(self, username: str, score_type: str) -> int:
        leaderboard = self.get_leaderboard(score_type, limit=1000)
        for i, entry in enumerate(leaderboard, 1):
            if entry['username'] == username:
                return i
        return 0
    
    def get_all_players_count(self) -> int:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM players')
            return cursor.fetchone()[0]
    
    def player_exists(self, username: str) -> bool:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT 1 FROM players WHERE username = ?', (username,))
            return cursor.fetchone() is not None


db_service = DatabaseService()
