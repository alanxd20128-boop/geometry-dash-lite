import pygame
import sys
import random

# Inicializar Pygame
pygame.init()

# Configuración de pantalla (Modo horizontal simulado o adaptable)
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Geometry Dash Lite - Pygame Edition")

clock = pygame.time.Clock()

# Colores (Texturas recicladas mediante formas geométricas)
BG_COLOR = (20, 20, 40)
GROUND_COLOR = (40, 160, 40)
PLAYER_COLOR = (255, 60, 60)
OBS_COLOR = (255, 220, 0)

# Jugador
player_x = 100
player_y = HEIGHT - 120
player_size = 40
player_vy = 0
gravity = 0.8
jump_strength = -13
is_jumping = False

# Obstáculos
obstacles = []
obstacle_timer = 0

font = pygame.font.SysFont(None, 36)
score = 0
game_over = False

def reset_game():
    global player_y, player_vy, is_jumping, obstacles, score, game_over
    player_y = HEIGHT - 120
    player_vy = 0
    is_jumping = False
    obstacles = []
    score = 0
    game_over = False

# Bucle principal de prueba
print("Iniciando simulación de Geometry Dash con Pygame...")
