# Jayden Chan Period 5
import pygame, asyncio, sys, copy, math, time

class Othello:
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

class MinimaxBot:
    def __init__(self, depth=3):
        self.depth = depth
        self.nodes_visited = 0
        self.WEIGHT_MATRIX = [
            [ 100, -20,  10,   5,   5,  10, -20,  100],
            [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
            [  10,  -2,   1,   1,   1,   1,  -2,   10],
            [   5,  -2,   1,   0,   0,   1,  -2,    5],
            [   5,  -2,   1,   0,   0,   1,  -2,    5],
            [  10,  -2,   1,   1,   1,   1,  -2,   10],
            [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
            [ 100, -20,  10,   5,   5,  10, -20,  100],
        ]
    def get_move(self, game):
        self.nodes_visited = 0
        ai_mark = game.current_player
        best_score = -math.inf
        best_move = None
        for move in game.get_legal_moves():
            simulated_game = copy.deepcopy(game)
            simulated_game.make_move(*move)
            score = self.minimax(simulated_game, self.depth - 1, ai_mark)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move
    def evaluate(self, game, ai_mark):
        opponent = 'W' if ai_mark == 'B' else 'B'
        positional_score = 0
        for r in range(Othello.SIZE):
            for c in range(Othello.SIZE):
                if game.board[r][c] == ai_mark:
                    positional_score += self.WEIGHT_MATRIX[r][c]
                elif game.board[r][c] == opponent:
                    positional_score -= self.WEIGHT_MATRIX[r][c]
        my_moves = len(game.get_legal_moves(ai_mark))
        opponent_moves = len(game.get_legal_moves(opponent))
        mobility_score = my_moves - opponent_moves
        black, white = game.get_score()
        if ai_mark == 'B':
            piece_difference = black - white
        else:
            piece_difference = white - black
        return positional_score + 5 * mobility_score + piece_difference
    def minimax(self, game, depth, ai_mark):
        self.nodes_visited += 1
        if game.is_terminal():
            black, white = game.get_score()
            if ai_mark == 'B':
                difference = black - white
            else:
                difference = white - black
            return difference * 1000
        if depth == 0:
            return self.evaluate(game, ai_mark)
        legal_moves = game.get_legal_moves()
        if not legal_moves:
            simulated_game = copy.deepcopy(game)
            simulated_game.current_player = 'W' if game.current_player == 'B' else 'B'
            return self.minimax(simulated_game, depth - 1, ai_mark)
        maximizing = game.current_player == ai_mark
        if maximizing:
            best_score = -math.inf
        else:
            best_score = math.inf
        for move in legal_moves:
            simulated_game = copy.deepcopy(game)
            simulated_game.make_move(*move)
            score = self.minimax(simulated_game, depth - 1, ai_mark)
            if maximizing:
                best_score = max(best_score, score)
            else:
                best_score = min(best_score, score)
        return best_score

class PygameOthello:
    def __init__(self, player_b=None, player_w=None):
        pygame.init()
        # Board customizations
        self.WIDTH, self.HEIGHT = 640, 640
        self.CELL_SIZE = self.WIDTH // Othello.SIZE
        self.PIECE_SIZE = self.CELL_SIZE // 2 * 0.9
        self.CELL_COLOR_1 = (0, 138, 0)
        self.CELL_COLOR_2 = (0, 130, 0)
        self.LINE_COLOR = (0, 64, 0)
        self.LINE_WIDTH = 1
        self.MOVE_SIZE = self.CELL_SIZE // 2 * 0.8
        self.MOVE_WIDTH = 7
        self.MOVE_COLOR_1 = (0, 100, 0)
        self.MOVE_COLOR_2 = (0, 50, 0)
        self.B_COLOR_1 = (0, 0, 0)
        self.B_COLOR_2 = (20, 20, 20)
        self.W_COLOR_1 = (255, 255, 255)
        self.W_COLOR_2 = (235, 235, 235)
        # Other
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        favicon = pygame.image.load("assets/favicon.png")
        pygame.display.set_icon(favicon)
        self.clock = pygame.time.Clock()
        self.game = Othello()
        self.players = {'B': player_b, 'W': player_w}
        self.previous_player = None
        self.last_status = "Your turn (B) | Press [R] to reset."
    def draw_board(self, show_legal_moves=True):
        # Cells and lines
        for r in range(Othello.SIZE):
            for c in range(Othello.SIZE):
                x = c * self.CELL_SIZE
                y = r * self.CELL_SIZE
                cell_color = self.CELL_COLOR_1 if (r + c) % 2 == 0 else self.CELL_COLOR_2
                pygame.draw.rect(self.screen, cell_color, (x, y, self.CELL_SIZE, self.CELL_SIZE))
        for i in range(Othello.SIZE + 1):
            pos = i * self.CELL_SIZE
            pygame.draw.line(self.screen, self.LINE_COLOR, (pos, 0), (pos, self.HEIGHT), self.LINE_WIDTH)
            pygame.draw.line(self.screen, self.LINE_COLOR, (0, pos), (self.WIDTH, pos), self.LINE_WIDTH)
        # Legal moves
        if not show_legal_moves:
            legal_moves = self.game.get_legal_moves()
            mouse_x, mouse_y = pygame.mouse.get_pos()
            mouse_r = mouse_y // self.CELL_SIZE
            mouse_c = mouse_x // self.CELL_SIZE
            for r, c in legal_moves:
                center_x = c * self.CELL_SIZE + self.CELL_SIZE // 2
                center_y = r * self.CELL_SIZE + self.CELL_SIZE // 2
                move_color = self.MOVE_COLOR_2 if mouse_r == r and mouse_c == c else self.MOVE_COLOR_1
                pygame.draw.circle(self.screen, move_color, (center_x, center_y), self.MOVE_SIZE, self.MOVE_WIDTH)
        # Pieces
        for r in range(Othello.SIZE):
            for c in range(Othello.SIZE):
                piece = self.game.board[r][c]
                center_x = c * self.CELL_SIZE + self.CELL_SIZE // 2
                center_y = r * self.CELL_SIZE + self.CELL_SIZE // 2
                if piece == 'B':
                    pygame.draw.circle(self.screen, self.B_COLOR_1, (center_x, center_y), self.PIECE_SIZE)
                    pygame.draw.circle(self.screen, self.B_COLOR_2, (center_x, center_y), self.PIECE_SIZE * 0.9)
                elif piece == 'W':
                    pygame.draw.circle(self.screen, self.W_COLOR_1, (center_x, center_y), self.PIECE_SIZE)
                    pygame.draw.circle(self.screen, self.W_COLOR_2, (center_x, center_y), self.PIECE_SIZE * 0.9)
    async def run(self):
        while True:
            active_agent = self.players[self.game.current_player]
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.game = Othello()
                    self.last_status = "Game reset! | Press [R] to reset."
                # Player's move
                if event.type == pygame.MOUSEBUTTONDOWN and active_agent is None and not self.game.is_terminal():
                    row = event.pos[1] // self.CELL_SIZE
                    column = event.pos[0] // self.CELL_SIZE
                    if (row, column) in self.game.get_legal_moves():
                        self.game.make_move(row, column)
            # Passing turns
            if not self.game.is_terminal():
                if not self.game.get_legal_moves():
                    self.previous_player = self.game.current_player
                    self.game.current_player = 'W' if self.game.current_player == 'B' else 'B'
                    self.last_status = self.previous_player + " has no legal moves. Turn passed."
            active_agent = self.players[self.game.current_player]
            # Agent's move
            if active_agent is not None and not self.game.is_terminal():
                self.draw_board()
                pygame.display.flip()
                start_time = time.perf_counter()
                move = active_agent.get_move(self.game)
                elapsed_ms = (time.perf_counter() - start_time) * 1000
                self.game.make_move(*move)
                self.last_status = "Nodes visited: " + str(active_agent.nodes_visited) + " | " + "Elapsed time: " + str(round(elapsed_ms, 3))  + " ms"
            # Win condition
            if self.game.is_terminal():
                winner = self.game.check_winner()
                result = "Winner: " + winner + "!" if winner else "It's a draw!"
                pygame.display.set_caption("GAME OVER. " + result + " | Press [R] to restart.")
            else:
                pygame.display.set_caption("Otbye | " + self.last_status)
            self.draw_board(False)
            pygame.display.flip()
            self.clock.tick(60)
            await asyncio.sleep(0)

app = PygameOthello(player_b=None, player_w=MinimaxBot(3))
asyncio.run(app.run())