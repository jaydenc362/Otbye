# Jayden Chan Period 5
import pygame, asyncio
from controller import Controller
from agent import MinimaxBot

app = Controller(player_b=None, player_w=MinimaxBot(3))
asyncio.run(app.run())