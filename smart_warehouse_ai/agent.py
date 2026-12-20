"""SMART WAREHOUSE AI CHALLENGE — STUDENT SUBMISSION

Submit this file only. You may use ANY AI algorithm or combination of algorithms.
Do not change the public class and method names below.

Interface:
    agent = Agent()
    agent.reset(obs)          # called at the beginning of EVERY evaluation episode
    action = agent.act(obs)   # called each turn; must return one of ACTIONS

Actions: 'UP', 'RIGHT', 'DOWN', 'LEFT'. Standard library is sufficient.
Do not alter core/ or use unknown future random outcomes or evaluation seeds.

Observation keys (documented by core/environment.py):
  grid, position, carrying, pickup, goal, step, steps_remaining,
  slip_probability, rewards, actions, map_name

IMPORTANT: Evaluation creates a NEW Agent for each episode. If you need training,
perform it inside your agent (e.g. in __init__/reset) using permitted information,
without inspecting future random draws or altering evaluation environments.
"""
from collections import deque
from typing import Dict, Optional, Tuple

ACTIONS = ('UP', 'RIGHT', 'DOWN', 'LEFT')

# Độ dời (d_row, d_col) của từng hành động.
MOVES = {
    'UP': (-1, 0),
    'RIGHT': (0, 1),
    'DOWN': (1, 0),
    'LEFT': (0, -1),
}

WALL = '#'                 # ký hiệu ô vật cản
DEFAULT_ACTION = 'UP'      # hành động mặc định an toàn

Cell = Tuple[int, int]


# --------------------------------------------------------------------------
# Hàm phụ trợ
# --------------------------------------------------------------------------

def is_free(grid, row: int, col: int) -> bool:
    """True nếu (row, col) nằm trong bản đồ và không phải vật cản '#'."""
    if row < 0 or row >= len(grid):
        return False
    if col < 0 or col >= len(grid[row]):
        return False
    return grid[row][col] != WALL


def choose_target(obs) -> Cell:
    """Mục tiêu hiện tại: goal nếu đang mang hàng, ngược lại là pickup."""
    target = obs['goal'] if obs['carrying'] else obs['pickup']
    return (int(target[0]), int(target[1]))

def bfs_first_action(grid, start: Cell, target: Cell) -> Optional[str]:
    """BFS tìm đường ngắn nhất từ start tới target.

    Trả về hành động đầu tiên trên đường đi, hoặc None nếu
    start == target hoặc không tồn tại đường đi.
    """
    if start == target:
        return None

    queue = deque([start])
    # parent[ô] = (ô trước đó, hành động đã dùng để tới ô này)
    parent: Dict[Cell, Optional[Tuple[Cell, str]]] = {start: None}

    while queue:
        cur = queue.popleft()
        if cur == target:
            break
        for action in ACTIONS:
            dr, dc = MOVES[action]
            nxt = (cur[0] + dr, cur[1] + dc)
            if nxt in parent or not is_free(grid, nxt[0], nxt[1]):
                continue
            parent[nxt] = (cur, action)
            queue.append(nxt)

    if target not in parent:
        return None

    # Truy ngược từ target về start để lấy hành động đầu tiên.
    cell, first_action = target, None
    while parent[cell] is not None:
        prev, action = parent[cell]
        first_action = action
        cell = prev
    return first_action

def safe_fallback_action(grid, pos: Cell) -> str:
    """Hành động dự phòng khi không có đường đi hoặc đã đứng ở mục tiêu.

    Ưu tiên một hướng đi hợp lệ (không đâm tường); nếu không có thì 'UP'.
    """
    for action in ACTIONS:
        dr, dc = MOVES[action]
        if is_free(grid, pos[0] + dr, pos[1] + dc):
            return action
    return DEFAULT_ACTION

class Agent:
    """Replace the placeholder logic with your team's chosen AI solution."""

    def __init__(self):
        # TODO: Initialize your model, policy, or search data structures.
        self.last_observation = None 

    def reset(self, obs):
        """Initialize the agent for a new episode (obs: dict)."""
        # TODO: Inspect the map, initialize state, and optionally plan/train.
        # Do not assume a fixed map, starting position, or random seed.
        self.last_observation = obs

    def act(self, obs) -> str:
        """Choose the next action based on the CURRENT observation.

        Return exactly one of: UP, RIGHT, DOWN, LEFT.
        The environment will apply the slip probability automatically.
        """
        # TODO: Replace the placeholder with your team's algorithm.
        self.last_observation = obs
        grid = obs['grid']
        pos = (int(obs['position'][0]), int(obs['position'][1]))
        action = bfs_first_action(grid, pos, choose_target(obs))
        return action if action is not None else safe_fallback_action(grid, pos)

    # Add your helper functions/classes in this file as needed.
