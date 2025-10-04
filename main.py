import pygame
import sys

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 40
FPS = 60

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 150, 255)
GREEN = (50, 255, 50)
RED = (255, 50, 50)
GRAY = (100, 100, 100)
BACKGROUND = (255, 100, 180)  # Яркий розово-малиновый фон

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Лабиринт")
clock = pygame.time.Clock()

# Лабиринт (1 - стена, 0 - проход)
maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

# Позиция игрока (в пикселях)
player_x = 1 * CELL_SIZE + CELL_SIZE // 2
player_y = 1 * CELL_SIZE + CELL_SIZE // 2
player_speed = 3  # Скорость движения в пикселях

# Позиция финиша
finish_x, finish_y = 13, 13

# Состояние игры
game_won = False
game_lost = False

# Функция для рисования лабиринта
def draw_maze():
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            x = col * CELL_SIZE
            y = row * CELL_SIZE
            if maze[row][col] == 1:
                pygame.draw.rect(screen, GRAY, (x, y, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, BLACK, (x, y, CELL_SIZE, CELL_SIZE), 2)

# Функция для рисования финиша
def draw_finish():
    x = finish_x * CELL_SIZE
    y = finish_y * CELL_SIZE
    pygame.draw.rect(screen, GREEN, (x + 5, y + 5, CELL_SIZE - 10, CELL_SIZE - 10))

# Функция для рисования игрока
def draw_player():
    pygame.draw.circle(screen, BLUE, (int(player_x), int(player_y)), CELL_SIZE // 3)

# Функция проверки столкновений с стенами
def check_collision(x, y, radius):
    # Проверяем все четыре точки вокруг круга
    points = [
        (x - radius, y),
        (x + radius, y),
        (x, y - radius),
        (x, y + radius)
    ]
    
    for px, py in points:
        grid_x = int(px // CELL_SIZE)
        grid_y = int(py // CELL_SIZE)
        
        if 0 <= grid_y < len(maze) and 0 <= grid_x < len(maze[0]):
            if maze[grid_y][grid_x] == 1:
                return True
    return False

# Функция проверки победы
def check_win():
    grid_x = int(player_x // CELL_SIZE)
    grid_y = int(player_y // CELL_SIZE)
    return grid_x == finish_x and grid_y == finish_y

# Основной игровой цикл
running = True

while running:
    clock.tick(FPS)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and (game_won or game_lost):
                # Перезапуск игры
                player_x = 1 * CELL_SIZE + CELL_SIZE // 2
                player_y = 1 * CELL_SIZE + CELL_SIZE // 2
                game_won = False
                game_lost = False
    
    # Управление (работает при зажатии клавиш)
    if not game_won and not game_lost:
        keys = pygame.key.get_pressed()
        new_x, new_y = player_x, player_y
        
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            new_y -= player_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            new_y += player_speed
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            new_x -= player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            new_x += player_speed
        
        # Проверка столкновения
        radius = CELL_SIZE // 3
        if not check_collision(new_x, player_y, radius):
            player_x = new_x
        else:
            game_lost = True
        
        if not check_collision(player_x, new_y, radius):
            player_y = new_y
        else:
            game_lost = True
        
        # Проверка победы
        if check_win():
            game_won = True
    
    # Отрисовка
    screen.fill(BACKGROUND)
    draw_maze()
    draw_finish()
    draw_player()
    
    # Отображение сообщения о победе
    if game_won:
        font = pygame.font.Font(None, 74)
        text = font.render("ПОБЕДА!", True, GREEN)
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        pygame.draw.rect(screen, WHITE, text_rect.inflate(20, 20))
        pygame.draw.rect(screen, BLACK, text_rect.inflate(20, 20), 3)
        screen.blit(text, text_rect)
        
        font_small = pygame.font.Font(None, 36)
        restart_text = font_small.render("Нажми R для перезапуска", True, BLACK)
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60))
        screen.blit(restart_text, restart_rect)
    
    # Отображение сообщения о проигрыше
    if game_lost:
        font = pygame.font.Font(None, 74)
        text = font.render("ПРОИГРЫШ!", True, RED)
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        pygame.draw.rect(screen, WHITE, text_rect.inflate(20, 20))
        pygame.draw.rect(screen, BLACK, text_rect.inflate(20, 20), 3)
        screen.blit(text, text_rect)
        
        font_small = pygame.font.Font(None, 36)
        restart_text = font_small.render("Нажми R для перезапуска", True, BLACK)
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60))
        screen.blit(restart_text, restart_rect)
    
    pygame.display.flip()

pygame.quit()
sys.exit()
