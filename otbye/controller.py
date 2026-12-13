import pygame, sys, time, asyncio
from model import Model
from view import View

class Controller:
    def __init__(self, player_b=None, player_w=None):
        pygame.init()
        self.screen = pygame.display.set_mode((View.WIDTH, View.HEIGHT))
        favicon = pygame.image.load("assets/favicon.png")
        pygame.display.set_icon(favicon)
        self.clock = pygame.time.Clock()
        self.model = Model()
        self.players = {'B': player_b, 'W': player_w}
        self.previous_player = None
        self.last_status = "Your turn (B) | Press [R] to reset."
    async def run(self):
        while True:
            active_agent = self.players[self.model.current_player]
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.model = Model()
                    self.last_status = "Game reset! | Press [R] to reset."
                # Player's move
                if event.type == pygame.MOUSEBUTTONDOWN and active_agent is None and not self.model.is_terminal():
                    row = event.pos[1] // View.CELL_SIZE
                    column = event.pos[0] // View.CELL_SIZE
                    if (row, column) in self.model.get_legal_moves():
                        self.model.make_move(row, column)
            # Passing turns
            if not self.model.is_terminal():
                if not self.model.get_legal_moves():
                    self.previous_player = self.model.current_player
                    self.model.current_player = 'W' if self.model.current_player == 'B' else 'B'
                    self.last_status = self.previous_player + " has no legal moves. Turn passed."
            active_agent = self.players[self.model.current_player]
            # Agent's move
            if active_agent is not None and not self.model.is_terminal():
                View.draw_board(self.screen, self.model)
                pygame.display.flip()
                await asyncio.sleep(0)
                start_time = time.perf_counter()
                move = active_agent.get_move(self.model)
                elapsed_ms = (time.perf_counter() - start_time) * 1000
                self.model.make_move(*move)
                self.last_status = "Nodes visited: " + str(active_agent.nodes_visited) + " | " + "Elapsed time: " + str(round(elapsed_ms, 3))  + " ms"
            # Win condition
            if self.model.is_terminal():
                winner = self.model.check_winner()
                result = "Winner: " + winner + "!" if winner else "It's a draw!"
                pygame.display.set_caption("GAME OVER. " + result + " | Press [R] to restart.")
            else:
                pygame.display.set_caption("Otbye | " + self.last_status)
            View.draw_board(self.screen, self.model, True)
            pygame.display.flip()
            self.clock.tick(60)
            await asyncio.sleep(0)