"""
猜数字求解器 - Flask 版本
运行: python app.py
访问: http://localhost:5000
"""

import os
from flask import Flask, render_template, request, jsonify
from itertools import product
from collections import Counter

app = Flask(__name__)

# ========== 核心算法函数 ==========

def generate_all_candidates(length=4, digits='012345'):
    """生成所有候选密码"""
    candidates = []
    for p in product(digits, repeat=length):
        if max(Counter(p).values()) <= 2:
            candidates.append(''.join(p))
    return candidates

ALL_CANDIDATES = generate_all_candidates()

def compute_feedback(guess, secret):
    """计算反馈"""
    full_correct = sum(1 for g, s in zip(guess, secret) if g == s)

    guess_remaining = []
    secret_remaining = []
    for g, s in zip(guess, secret):
        if g != s:
            guess_remaining.append(g)
            secret_remaining.append(s)

    guess_count = Counter(guess_remaining)
    secret_count = Counter(secret_remaining)
    partial_correct = sum(min(guess_count[d], secret_count[d]) for d in guess_count if d in secret_count)

    wrong_count = len(guess) - full_correct - partial_correct
    return '1' * full_correct + '2' * partial_correct + '0' * wrong_count

def get_possible_candidates(history):
    """根据历史获取可能的候选"""
    candidates = ALL_CANDIDATES
    for guess, feedback in history:
        candidates = [c for c in candidates if compute_feedback(guess, c) == feedback]
    return candidates

def partition_candidates(guess, candidates):
    """根据猜测将候选分组"""
    groups = {}
    for c in candidates:
        fb = compute_feedback(guess, c)
        if fb not in groups:
            groups[fb] = []
        groups[fb].append(c)
    return groups

def choose_best_guess_simple(candidates):
    """简单 Minimax 算法"""
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]

    best_guess = None
    min_max_group = float('inf')

    for guess in candidates:
        groups = partition_candidates(guess, candidates)
        max_group = max(len(g) for g in groups.values())
        if max_group < min_max_group:
            min_max_group = max_group
            best_guess = guess

    return best_guess

# 预计算数据（简化版，只包含 layer1）
PRECOMPUTE_LAYER1 = {
    "0000": "0045", "1000": "0245", "2000": "1445", "1100": "1524",
    "1200": "0414", "2200": "4034", "1110": "0245", "1120": "1433",
    "1220": "0035", "2220": "1401", "1111": None, "1122": "0112",
    "1222": "0012", "2222": "0012"
}

def solve_game(history):
    """
    求解游戏
    history: [{"guess": "0123", "feedback": "1200"}, ...]
    返回: {"next_guess": "1234", "candidates": ["1234", ...], "count": 10}
    """
    history_tuples = [(h["guess"], h["feedback"]) for h in history]
    candidates = get_possible_candidates(history_tuples)
    count = len(candidates)

    if count == 0:
        return {"next_guess": None, "candidates": [], "count": 0, "status": "error"}
    if count == 1:
        return {"next_guess": candidates[0], "candidates": candidates, "count": 1, "status": "solved"}

    # 尝试使用预计算数据
    attempts = len(history)
    next_guess = None

    if attempts == 1:
        first_fb = history[0]["feedback"]
        next_guess = PRECOMPUTE_LAYER1.get(first_fb)

    if not next_guess:
        next_guess = choose_best_guess_simple(candidates)

    return {
        "next_guess": next_guess,
        "candidates": candidates[:15] if count <= 15 else [],  # 只返回前15个用于展示
        "count": count,
        "status": "continue"
    }

# ========== 路由 ==========

@app.route('/')
def index():
    """首页"""
    return render_template('index.html')

@app.route('/api/solve', methods=['POST'])
def api_solve():
    """求解 API"""
    data = request.get_json()
    history = data.get('history', [])

    result = solve_game(history)
    return jsonify(result)

if __name__ == '__main__':
    # 本地开发
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
