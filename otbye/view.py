import pygame
from model import Model

class View:
    WIDTH, HEIGHT = 640, 640
    CELL_SIZE = WIDTH // Model.SIZE
    PIECE_SIZE = CELL_SIZE // 2 * 0.9
    CELL_COLOR_1 = (0, 138, 0)
    CELL_COLOR_2 = (0, 130, 0)
    LINE_COLOR = (0, 64, 0)
    LINE_WIDTH = 1
    MOVE_SIZE = CELL_SIZE // 2 * 0.8
    MOVE_WIDTH = 7
    MOVE_COLOR_1 = (0, 100, 0)
    MOVE_COLOR_2 = (0, 50, 0)
    B_COLOR_1 = (0, 0, 0)
    B_COLOR_2 = (20, 20, 20)
    W_COLOR_1 = (255, 255, 255)
    W_COLOR_2 = (235, 235, 235)
    def draw_board(screen, model, show_legal_moves=False):
        # Cells and lines
        for r in range(Model.SIZE):
            for c in range(Model.SIZE):
                x = c * View.CELL_SIZE
                y = r * View.CELL_SIZE
                cell_color = View.CELL_COLOR_1 if (r + c) % 2 == 0 else View.CELL_COLOR_2
                pygame.draw.rect(screen, cell_color, (x, y, View.CELL_SIZE, View.CELL_SIZE))
        for i in range(Model.SIZE + 1):
            pos = i * View.CELL_SIZE
            pygame.draw.line(screen, View.LINE_COLOR, (pos, 0), (pos, View.HEIGHT), View.LINE_WIDTH)
            pygame.draw.line(screen, View.LINE_COLOR, (0, pos), (View.WIDTH, pos), View.LINE_WIDTH)
        # Legal moves
        if show_legal_moves:
            legal_moves = model.get_legal_moves()
            mouse_x, mouse_y = pygame.mouse.get_pos()
            mouse_r = mouse_y // View.CELL_SIZE
            mouse_c = mouse_x // View.CELL_SIZE
            for r, c in legal_moves:
                center_x = c * View.CELL_SIZE + View.CELL_SIZE // 2
                center_y = r * View.CELL_SIZE + View.CELL_SIZE // 2
                move_color = View.MOVE_COLOR_2 if mouse_r == r and mouse_c == c else View.MOVE_COLOR_1
                pygame.draw.circle(screen, move_color, (center_x, center_y), View.MOVE_SIZE, View.MOVE_WIDTH)
        # Pieces
        for r in range(Model.SIZE):
            for c in range(Model.SIZE):
                piece = model.board[r][c]
                center_x = c * View.CELL_SIZE + View.CELL_SIZE // 2
                center_y = r * View.CELL_SIZE + View.CELL_SIZE // 2
                if piece == 'B':
                    pygame.draw.circle(screen, View.B_COLOR_1, (center_x, center_y), View.PIECE_SIZE)
                    pygame.draw.circle(screen, View.B_COLOR_2, (center_x, center_y), View.PIECE_SIZE * 0.9)
                elif piece == 'W':
                    pygame.draw.circle(screen, View.W_COLOR_1, (center_x, center_y), View.PIECE_SIZE)
                    pygame.draw.circle(screen, View.W_COLOR_2, (center_x, center_y), View.PIECE_SIZE * 0.9)