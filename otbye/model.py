class Model:
    SIZE = 8
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1), (0, -1),
        (0, 1), (1, -1), (1, 0), (1, 1)
    ]
    def __init__(self):
        self.board = [[' ' for _ in range(self.SIZE)] for _ in range(self.SIZE)]
        self.board[3][3] = 'W'
        self.board[4][4] = 'W'
        self.board[3][4] = 'B'
        self.board[4][3] = 'B'
        self.current_player = 'B'
    def in_bounds(self, r, c):
        return 0 <= r < self.SIZE and 0 <= c < self.SIZE
    def get_flips_in_direction(self, r, c, dr, dc, player):
        flips = []
        curr_r, curr_c = r + dr, c + dc
        opponent = 'W' if player == 'B' else 'B'
        while self.in_bounds(curr_r, curr_c):
            piece = self.board[curr_r][curr_c]
            if piece == opponent:
                flips.append((curr_r, curr_c))
            elif piece == player: return flips if flips else []
            else: return []
            curr_r += dr
            curr_c += dc
        return []
    def get_flips(self, r, c, player):
        if not self.in_bounds(r, c): return []
        if self.board[r][c] != ' ': return []
        flips = []
        for dr, dc in self.DIRECTIONS:
            directional_flips = self.get_flips_in_direction(r, c, dr, dc, player)
            flips.extend(directional_flips)
        return flips
    def get_legal_moves(self, player=None):
        if player is None:
            player = self.current_player
        moves = []
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                if self.get_flips(r, c, player):
                    moves.append((r, c))
        return moves
    def make_move(self, r, c):
        flips = self.get_flips(r, c, self.current_player)
        self.board[r][c] = self.current_player
        for flip_r, flip_c in flips:
            self.board[flip_r][flip_c] = self.current_player
        self.current_player = 'W' if self.current_player == 'B' else 'B'
    def is_terminal(self):
        return len(self.get_legal_moves('B')) == 0 and len(self.get_legal_moves('W')) == 0
    def get_score(self):
        black, white = 0, 0
        for row in self.board:
            for piece in row:
                if piece == 'B': black += 1
                elif piece == 'W': white += 1
        return black, white
    def check_winner(self):
        if not self.is_terminal(): return None
        black, white = self.get_score()
        if black > white: return 'B'
        elif white > black: return 'W'
        return 'Draw'