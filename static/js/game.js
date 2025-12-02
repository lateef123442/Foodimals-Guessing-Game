let currentPlayer = null;
let gameState = {};

document.addEventListener('DOMContentLoaded', () => {
    initAuth();
    initMenu();
    initGame();
    initScreens();
});

function showScreen(screenId) {
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    document.getElementById(screenId).classList.add('active');
}

function initAuth() {
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            tabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            document.querySelectorAll('.auth-form').forEach(f => f.classList.remove('active'));
            document.getElementById(`${btn.dataset.tab}-form`).classList.add('active');
        });
    });
    
    document.getElementById('login-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = document.getElementById('login-username').value;
        const password = document.getElementById('login-password').value;
        
        const res = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        
        const data = await res.json();
        if (data.success) {
            currentPlayer = data.player;
            showMenu();
        } else {
            document.getElementById('auth-error').textContent = data.error;
        }
    });
    
    document.getElementById('register-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = document.getElementById('register-username').value;
        const password = document.getElementById('register-password').value;
        
        const res = await fetch('/api/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        
        const data = await res.json();
        if (data.success) {
            currentPlayer = data.player;
            showMenu();
        } else {
            document.getElementById('auth-error').textContent = data.error;
        }
    });
    
    document.getElementById('guest-btn').addEventListener('click', async () => {
        const res = await fetch('/api/guest', { method: 'POST' });
        const data = await res.json();
        if (data.success) {
            currentPlayer = data.player;
            showMenu();
        }
    });
    
    document.getElementById('logout-btn').addEventListener('click', async () => {
        await fetch('/api/logout', { method: 'POST' });
        currentPlayer = null;
        showScreen('auth-screen');
    });
}

function showMenu() {
    updatePlayerDisplay();
    checkDailyChallenge();
    showScreen('menu-screen');
}

function updatePlayerDisplay() {
    if (!currentPlayer) return;
    
    document.getElementById('player-name').textContent = currentPlayer.username;
    document.getElementById('player-rank').textContent = currentPlayer.rank_title;
    document.getElementById('player-level').textContent = currentPlayer.level;
    document.getElementById('player-coins').textContent = currentPlayer.coins;
    
    const xpPercent = (currentPlayer.xp / currentPlayer.xp_for_next_level) * 100;
    document.getElementById('xp-fill').style.width = `${xpPercent}%`;
    document.getElementById('xp-text').textContent = `${currentPlayer.xp} / ${currentPlayer.xp_for_next_level} XP`;
}

async function checkDailyChallenge() {
    const res = await fetch('/api/daily_status');
    const data = await res.json();
    
    const banner = document.getElementById('daily-banner');
    if (data.success && data.available) {
        banner.classList.remove('hidden');
        document.getElementById('streak-badge').textContent = `Streak: ${data.streak}`;
    } else {
        banner.classList.add('hidden');
    }
}

function initMenu() {
    document.getElementById('play-btn').addEventListener('click', () => {
        updateDifficultyButtons();
        showScreen('difficulty-screen');
    });
    
    document.getElementById('daily-btn').addEventListener('click', async () => {
        const res = await fetch('/api/daily_status');
        const data = await res.json();
        
        if (data.success && data.available) {
            startGame('Medium', true);
        } else {
            alert('You already completed today\'s Daily Challenge! Come back tomorrow.');
        }
    });
    
    document.getElementById('collection-btn').addEventListener('click', () => loadCollection());
    document.getElementById('leaderboard-btn').addEventListener('click', () => loadLeaderboard());
    document.getElementById('shop-btn').addEventListener('click', () => loadShop());
    document.getElementById('achievements-btn').addEventListener('click', () => loadAchievements());
}

function updateDifficultyButtons() {
    document.querySelectorAll('.difficulty-btn').forEach(btn => {
        const requiredLevel = parseInt(btn.dataset.level);
        if (currentPlayer.level >= requiredLevel) {
            btn.classList.remove('locked');
            btn.onclick = () => startGame(btn.dataset.diff, false);
        } else {
            btn.classList.add('locked');
            btn.onclick = null;
        }
    });
}

async function startGame(difficulty, isDaily) {
    const res = await fetch('/api/start_game', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ difficulty, is_daily: isDaily })
    });
    
    const data = await res.json();
    if (data.success) {
        gameState = {
            round: data.round,
            totalRounds: data.total_rounds,
            score: data.score,
            correctGuesses: data.correct_guesses,
            isDaily: isDaily
        };
        updateGameDisplay(data);
        showScreen('game-screen');
        document.getElementById('guess-input').focus();
    } else {
        alert(data.error);
    }
}

function updateGameDisplay(data) {
    document.getElementById('round-info').textContent = `Round ${data.round}/${data.total_rounds}`;
    document.getElementById('score-info').textContent = `Score: ${data.score}`;
    document.getElementById('foodimal-description').textContent = data.description;
    document.getElementById('scrambled-name').textContent = data.scrambled.toUpperCase();
    
    const rarityBadge = document.getElementById('rarity-badge');
    rarityBadge.textContent = data.rarity;
    rarityBadge.className = `rarity-badge ${data.rarity}`;
    
    document.getElementById('difficulty-badge').textContent = data.difficulty;
    document.getElementById('hints-left').textContent = '3';
    document.getElementById('attempts-left').textContent = '5 attempts remaining';
    document.getElementById('hints-container').innerHTML = '';
    document.getElementById('guess-input').value = '';
    document.getElementById('guess-feedback').textContent = '';
    document.getElementById('guess-feedback').className = 'feedback';
}

function initGame() {
    document.getElementById('guess-btn').addEventListener('click', makeGuess);
    document.getElementById('guess-input').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') makeGuess();
    });
    
    document.getElementById('hint-btn').addEventListener('click', getHint);
    document.getElementById('skip-btn').addEventListener('click', skipRound);
    
    document.getElementById('next-round-btn').addEventListener('click', nextRound);
    document.getElementById('end-game-btn').addEventListener('click', endGame);
    
    document.getElementById('play-again-btn').addEventListener('click', () => {
        updateDifficultyButtons();
        showScreen('difficulty-screen');
    });
    
    document.getElementById('back-to-menu-btn').addEventListener('click', () => {
        refreshPlayer();
        showMenu();
    });
}

async function makeGuess() {
    const guess = document.getElementById('guess-input').value.trim();
    if (!guess) return;
    
    const res = await fetch('/api/guess', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ guess })
    });
    
    const data = await res.json();
    
    if (data.correct) {
        showResult(true, data);
    } else if (data.out_of_attempts) {
        showResult(false, data);
    } else {
        const feedback = document.getElementById('guess-feedback');
        feedback.textContent = `${data.hint} (${data.attempts_left} attempts left)`;
        feedback.className = 'feedback hint';
        document.getElementById('attempts-left').textContent = `${data.attempts_left} attempts remaining`;
        document.getElementById('guess-input').value = '';
    }
}

async function getHint() {
    const res = await fetch('/api/hint', { method: 'POST' });
    const data = await res.json();
    
    if (data.success) {
        const container = document.getElementById('hints-container');
        const hintDiv = document.createElement('div');
        hintDiv.className = 'hint-item';
        hintDiv.textContent = `💡 ${data.hint}`;
        container.appendChild(hintDiv);
        
        document.getElementById('hints-left').textContent = data.hints_remaining;
    } else {
        alert(data.error);
    }
}

async function skipRound() {
    const res = await fetch('/api/skip', { method: 'POST' });
    const data = await res.json();
    
    if (data.success) {
        showResult(false, { ...data, skipped: true });
    }
}

function showResult(correct, data) {
    const resultIcon = document.getElementById('result-icon');
    const resultTitle = document.getElementById('result-title');
    const resultCard = document.getElementById('result-card');
    
    if (correct) {
        resultIcon.textContent = '🎉';
        resultTitle.textContent = 'Correct!';
        resultTitle.style.color = '#4CAF50';
    } else {
        resultIcon.textContent = data.skipped ? '⏭️' : '😅';
        resultTitle.textContent = data.skipped ? 'Skipped!' : 'Out of Attempts!';
        resultTitle.style.color = '#FF9800';
    }
    
    document.getElementById('result-answer').textContent = data.answer;
    document.getElementById('result-fact').textContent = data.fun_fact || '';
    
    const rewardsDiv = document.getElementById('result-rewards');
    if (correct && data.xp_earned) {
        rewardsDiv.classList.remove('hidden');
        document.getElementById('reward-xp').textContent = data.xp_earned;
        document.getElementById('reward-coins').textContent = data.coins_earned;
    } else {
        rewardsDiv.classList.add('hidden');
    }
    
    const nextBtn = document.getElementById('next-round-btn');
    const endBtn = document.getElementById('end-game-btn');
    
    if (data.game_over) {
        nextBtn.classList.add('hidden');
        endBtn.classList.remove('hidden');
    } else {
        nextBtn.classList.remove('hidden');
        endBtn.classList.add('hidden');
    }
    
    showScreen('result-screen');
}

async function nextRound() {
    const res = await fetch('/api/next_round', { method: 'POST' });
    const data = await res.json();
    
    if (data.success) {
        if (data.score !== undefined) {
            gameState.round = data.round;
            gameState.score = data.score;
            updateGameDisplay(data);
            showScreen('game-screen');
            document.getElementById('guess-input').focus();
        } else {
            showGameOver(data);
        }
    }
}

async function endGame() {
    const res = await fetch('/api/end_game', { method: 'POST' });
    const data = await res.json();
    
    if (data.success) {
        showGameOver(data);
    }
}

function showGameOver(data) {
    document.getElementById('gameover-title').textContent = data.is_perfect ? '🏆 Perfect Game!' : '🎮 Game Complete!';
    document.getElementById('final-score').textContent = data.score;
    document.getElementById('correct-count').textContent = data.correct;
    document.getElementById('total-count').textContent = data.total;
    document.getElementById('xp-earned').textContent = data.xp_earned;
    document.getElementById('coins-earned').textContent = data.coins_earned;
    
    const levelUpMsg = document.getElementById('level-up-msg');
    if (data.leveled_up) {
        levelUpMsg.classList.remove('hidden');
        document.getElementById('new-level').textContent = data.new_level;
    } else {
        levelUpMsg.classList.add('hidden');
    }
    
    if (data.player) {
        currentPlayer = data.player;
    }
    
    showScreen('gameover-screen');
}

async function refreshPlayer() {
    const res = await fetch('/api/player');
    const data = await res.json();
    if (data.success) {
        currentPlayer = data.player;
        updatePlayerDisplay();
    }
}

async function loadCollection() {
    const res = await fetch('/api/collection');
    const data = await res.json();
    
    if (data.success) {
        document.getElementById('collection-progress').textContent = 
            `${data.collected_count} / ${data.total_count} Collected`;
        
        const grid = document.getElementById('collection-grid');
        grid.innerHTML = data.collection.map(item => `
            <div class="collection-item ${item.collected ? 'collected' : 'locked'}">
                <div class="collection-name">${item.name}</div>
                <div class="rarity-badge ${item.rarity}" style="font-size: 0.7rem; padding: 2px 8px; margin-top: 5px;">${item.rarity}</div>
            </div>
        `).join('');
        
        showScreen('collection-screen');
    }
}

async function loadLeaderboard() {
    const res = await fetch('/api/leaderboard');
    const data = await res.json();
    
    if (data.success) {
        renderLeaderboard(data.high_scores, data.current_user);
        
        document.querySelectorAll('.lb-tab').forEach(tab => {
            tab.addEventListener('click', () => {
                document.querySelectorAll('.lb-tab').forEach(t => t.classList.remove('active'));
                tab.classList.add('active');
                
                const scores = tab.dataset.lb === 'high_scores' ? data.high_scores : data.xp_scores;
                renderLeaderboard(scores, data.current_user);
            });
        });
        
        showScreen('leaderboard-screen');
    }
}

function renderLeaderboard(scores, currentUser) {
    const list = document.getElementById('leaderboard-list');
    
    if (!scores || scores.length === 0) {
        list.innerHTML = '<p style="text-align: center; color: var(--text-dim);">No scores yet. Be the first!</p>';
        return;
    }
    
    list.innerHTML = scores.map((entry, i) => {
        const rank = i === 0 ? '🥇' : i === 1 ? '🥈' : i === 2 ? '🥉' : `${i + 1}`;
        const isCurrentUser = entry.username === currentUser;
        return `
            <div class="lb-entry ${isCurrentUser ? 'current-user' : ''}">
                <span class="lb-rank">${rank}</span>
                <span class="lb-name">${entry.username}</span>
                <span class="lb-score">${entry.score}</span>
            </div>
        `;
    }).join('');
}

async function loadShop() {
    const res = await fetch('/api/shop');
    const data = await res.json();
    
    if (data.success) {
        document.getElementById('shop-coins').textContent = data.coins;
        
        const grid = document.getElementById('shop-grid');
        
        if (data.items.length === 0) {
            grid.innerHTML = '<p style="text-align: center; color: var(--text-dim);">You\'ve unlocked all items!</p>';
        } else {
            grid.innerHTML = data.items.map(item => `
                <div class="shop-item">
                    <div class="shop-item-info">
                        <span class="shop-item-name">${item.name}</span>
                        <span class="shop-item-meta">${item.rarity} | ${item.difficulty}</span>
                    </div>
                    <button class="btn btn-primary shop-item-btn" 
                            onclick="buyItem(${item.id})" 
                            ${!item.affordable ? 'disabled' : ''}>
                        ${item.cost} 💰
                    </button>
                </div>
            `).join('');
        }
        
        showScreen('shop-screen');
    }
}

async function buyItem(id) {
    const res = await fetch('/api/buy', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
    });
    
    const data = await res.json();
    
    if (data.success) {
        alert(data.message);
        currentPlayer.coins = data.coins;
        loadShop();
    } else {
        alert(data.error);
    }
}

async function loadAchievements() {
    const res = await fetch('/api/achievements');
    const data = await res.json();
    
    if (data.success) {
        document.getElementById('achievement-progress').textContent = 
            `${data.unlocked_count} / 12 Unlocked`;
        
        const list = document.getElementById('achievements-list');
        list.innerHTML = data.achievements.map(ach => `
            <div class="achievement-item ${ach.unlocked ? '' : 'locked'}">
                <span class="achievement-icon">${ach.icon}</span>
                <div class="achievement-info">
                    <div class="achievement-name">${ach.name}</div>
                    <div class="achievement-desc">${ach.description}</div>
                </div>
                ${ach.unlocked ? '<span class="achievement-check">✓</span>' : ''}
            </div>
        `).join('');
        
        showScreen('achievements-screen');
    }
}

function initScreens() {
    document.querySelectorAll('.back-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const target = btn.dataset.back;
            if (target === 'menu') {
                showMenu();
            } else {
                showScreen(`${target}-screen`);
            }
        });
    });
}
