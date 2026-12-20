"""SMART WAREHOUSE AI CHALLENGE — BẢN THỰC NGHIỆM V1: BFS thuần (Open-loop)

Khác với agent.py chính (BFS + Re-planning):
  - Chỉ chạy BFS MỘT LẦN trong reset(obs) để lập toàn bộ kế hoạch
    start -> pickup -> goal (hoặc start -> goal nếu đã mang hàng).
  - act(obs) chỉ phát lại lần lượt từng hành động trong kế hoạch đó,
    KHÔNG nhìn lại vị trí thực tế và KHÔNG tính lại đường đi.
  - Nếu robot bị trượt lệch, nó vẫn tiếp tục chạy các hành động còn lại
    của kế hoạch cũ (đây chính là điểm yếu cần so sánh trong thực nghiệm).

Giao diện: Agent(), reset(obs), act(obs) -> 'UP' | 'RIGHT' | 'DOWN' | 'LEFT'.
Chỉ dùng thư viện chuẩn.
"""

from collections import deque
from typing import Dict, List, Optional, Tuple

ACTIONS = ('UP', 'RIGHT', 'DOWN', 'LEFT')

# Độ dời (d_row, d_col) của từng hành động.
MOVES = {
    'UP': (-1, 0),
    'RIGHT': (0, 1),
    'DOWN': (1, 0),
    'LEFT': (0, -1),
}

WALL = '#'                 # ký hiệu ô vật cản
DEFAULT_ACTION = 'UP'      # hành động mặc định khi hết kế hoạch

Cell = Tuple[int, int]


def is_free(grid, row: int, col: int) -> bool:
    """True nếu (row, col) nằm trong bản đồ và không phải vật cản '#'."""
    if row < 0 or row >= len(grid):
        return False
    if col < 0 or col >= len(grid[row]):
        return False
    return grid[row][col] != WALL


def bfs_path(grid, start: Cell, target: Cell) -> Optional[List[str]]:
    """BFS tìm đường ngắn nhất; trả về TOÀN BỘ danh sách hành động.

    Trả về [] nếu start == target, None nếu không có đường đi.
    """
    if start == target:
        return []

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

    # Truy ngược từ target về start rồi đảo lại thành thứ tự đi.
    path: List[str] = []
    cell = target
    while parent[cell] is not None:
        prev, action = parent[cell]
        path.append(action)
        cell = prev
    path.reverse()
    return path


class Agent:
    """Tác tử BFS Open-loop: lập kế hoạch một lần, sau đó chỉ thực thi."""

    def __init__(self):
        self.plan: List[str] = []
        self.step_index = 0
        self.last_observation = None

    def reset(self, obs):
        """Đầu episode: chạy BFS một lần để dựng toàn bộ kế hoạch."""
        self.last_observation = obs
        self.step_index = 0
        self.plan = []

        grid = obs['grid']
        start = (int(obs['position'][0]), int(obs['position'][1]))
        pickup = (int(obs['pickup'][0]), int(obs['pickup'][1]))
        goal = (int(obs['goal'][0]), int(obs['goal'][1]))

        if obs['carrying']:
            # Đã mang hàng: chỉ cần đi tới điểm giao.
            leg = bfs_path(grid, start, goal)
            self.plan = leg if leg is not None else []
        else:
            # Chưa mang hàng: start -> pickup rồi pickup -> goal.
            leg1 = bfs_path(grid, start, pickup)
            leg2 = bfs_path(grid, pickup, goal)
            if leg1 is not None and leg2 is not None:
                self.plan = leg1 + leg2

    def act(self, obs) -> str:
        """Phát lại hành động kế tiếp của kế hoạch cũ (không re-plan)."""
        self.last_observation = obs
        if self.step_index < len(self.plan):
            action = self.plan[self.step_index]
            self.step_index += 1
            return action
        return DEFAULT_ACTION   # hết kế hoạch hoặc không có đường đi