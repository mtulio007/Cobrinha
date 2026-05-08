"""
Jogo da Cobrinha - Estilo Tetris
Um jogo clássico da cobrinha com interface tetris-like
"""

import sys
try:
    import pygame
except ImportError:
    print("Erro: pygame não encontrado. Instale com 'pip install pygame'.")
    sys.exit(1)
import random
from enum import Enum
from collections import deque

# Dimensões do jogo
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE

# Cores (tema Tetris)
COLOR_BG = (25, 25, 25)
COLOR_GRID = (40, 40, 40)
COLOR_SNAKE = (0, 255, 0)
COLOR_SNAKE_HEAD = (0, 200, 0)
COLOR_FOOD = (255, 100, 0)
COLOR_TEXT = (255, 255, 255)
COLOR_BORDER = (100, 100, 100)

# FPS
FPS = 10


class Direction(Enum):
    """Direções de movimento"""
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


class SnakeGame:
    """Classe principal do jogo da cobrinha"""
    
    def __init__(self):
        """Inicializa o jogo"""
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("🐍 Snake - Estilo Tetris")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        self.reset_game()
    
    def reset_game(self):
        """Reseta o estado do jogo"""
        # Posição inicial da cobrinha (centro do grid)
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        
        self.snake = deque([
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ])
        
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False
        self.start_time = pygame.time.get_ticks()
    
    def spawn_food(self):
        """Gera comida em posição aleatória"""
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in self.snake:
                return (x, y)
    
    def handle_events(self):
        """Processa eventos do jogo"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and self.direction != Direction.DOWN:
                    self.next_direction = Direction.UP
                elif event.key == pygame.K_DOWN and self.direction != Direction.UP:
                    self.next_direction = Direction.DOWN
                elif event.key == pygame.K_LEFT and self.direction != Direction.RIGHT:
                    self.next_direction = Direction.LEFT
                elif event.key == pygame.K_RIGHT and self.direction != Direction.LEFT:
                    self.next_direction = Direction.RIGHT
                elif event.key == pygame.K_SPACE and self.game_over:
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    return False
        
        return True
    
    def update(self):
        """Atualiza a lógica do jogo"""
        if self.game_over:
            return
        
        self.direction = self.next_direction
        
        # Calcula nova posição da cabeça
        head_x, head_y = self.snake[0]
        dir_x, dir_y = self.direction.value
        new_head = (head_x + dir_x, head_y + dir_y)
        
        # Verifica colisão com paredes
        new_x, new_y = new_head
        if new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            self.game_over = True
            return
        
        # Verifica colisão com o próprio corpo
        if new_head in self.snake:
            self.game_over = True
            return
        
        # Move a cobrinha
        self.snake.appendleft(new_head)
        
        # Verifica se comeu a comida
        if new_head == self.food:
            self.score += 10
            self.food = self.spawn_food()
        else:
            self.snake.pop()
    
    def draw(self):
        """Desenha o jogo"""
        self.screen.fill(COLOR_BG)
        
        # Desenha grid
        self.draw_grid()
        
        # Desenha comida
        self.draw_food()
        
        # Desenha cobrinha
        self.draw_snake()
        
        # Desenha UI
        self.draw_ui()
        
        pygame.display.flip()
    
    def draw_grid(self):
        """Desenha o grid de fundo"""
        for x in range(0, WINDOW_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (0, y), (WINDOW_WIDTH, y))
        
        # Desenha borda
        pygame.draw.rect(self.screen, COLOR_BORDER, (0, 0, WINDOW_WIDTH, WINDOW_HEIGHT), 2)
    
    def draw_snake(self):
        """Desenha a cobrinha"""
        for i, (x, y) in enumerate(self.snake):
            rect = pygame.Rect(x * GRID_SIZE + 2, y * GRID_SIZE + 2, 
                             GRID_SIZE - 4, GRID_SIZE - 4)
            
            if i == 0:
                # Cabeça
                pygame.draw.rect(self.screen, COLOR_SNAKE_HEAD, rect)
                pygame.draw.rect(self.screen, COLOR_TEXT, rect, 2)
            else:
                # Corpo
                pygame.draw.rect(self.screen, COLOR_SNAKE, rect)
                pygame.draw.rect(self.screen, COLOR_SNAKE_HEAD, rect, 1)
    
    def draw_food(self):
        """Desenha a comida"""
        x, y = self.food
        rect = pygame.Rect(x * GRID_SIZE + 4, y * GRID_SIZE + 4, 
                         GRID_SIZE - 8, GRID_SIZE - 8)
        pygame.draw.rect(self.screen, COLOR_FOOD, rect)
        pygame.draw.rect(self.screen, COLOR_TEXT, rect, 1)
    
    def draw_ui(self):
        """Desenha a interface do usuário"""
        # Pontuação
        score_text = self.font_medium.render(f"Score: {self.score}", True, COLOR_TEXT)
        self.screen.blit(score_text, (10, 10))
        
        # Comprimento da cobrinha
        length_text = self.font_small.render(f"Tamanho: {len(self.snake)}", True, COLOR_TEXT)
        self.screen.blit(length_text, (WINDOW_WIDTH - 180, 10))
        
        # Tela de Game Over
        if self.game_over:
            self.draw_game_over_screen()
    
    def draw_game_over_screen(self):
        """Desenha a tela de game over"""
        # Overlay semi-transparente
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # Textos
        game_over_text = self.font_large.render("GAME OVER", True, COLOR_FOOD)
        final_score_text = self.font_medium.render(f"Pontuação Final: {self.score}", 
                                                    True, COLOR_TEXT)
        restart_text = self.font_small.render("Pressione ESPAÇO para jogar novamente", 
                                              True, COLOR_TEXT)
        
        # Posiciona os textos
        game_over_rect = game_over_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 60))
        final_score_rect = final_score_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        restart_rect = restart_text.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60))
        
        self.screen.blit(game_over_text, game_over_rect)
        self.screen.blit(final_score_text, final_score_rect)
        self.screen.blit(restart_text, restart_rect)
    
    def run(self):
        """Loop principal do jogo"""
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """Função principal"""
    game = SnakeGame()
    game.run()


if __name__ == "__main__":
    main()
