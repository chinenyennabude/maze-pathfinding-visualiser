import pygame
import random

WIDTH, HEIGHT = 600, 600
ROWS, COLS = 20, 20
CELL_SIZE = WIDTH // COLS

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Generator DFS")

class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.walls = [True, True, True, True]  # top, right, bottom, left
        self.visited = False

    def draw(self):
        x = self.col * CELL_SIZE
        y = self.row * CELL_SIZE

        if self.visited:
            pygame.draw.rect(screen, (40, 40, 40), (x, y, CELL_SIZE, CELL_SIZE))

        if self.walls[0]:
            pygame.draw.line(screen, (255,255,255), (x, y), (x + CELL_SIZE, y), 2)
        if self.walls[1]:
            pygame.draw.line(screen, (255,255,255), (x + CELL_SIZE, y), (x + CELL_SIZE, y + CELL_SIZE), 2)
        if self.walls[2]:
            pygame.draw.line(screen, (255,255,255), (x + CELL_SIZE, y + CELL_SIZE), (x, y + CELL_SIZE), 2)
        if self.walls[3]:
            pygame.draw.line(screen, (255,255,255), (x, y + CELL_SIZE), (x, y), 2)

grid = [[Cell(r, c) for c in range(COLS)] for r in range(ROWS)]

def draw_grid():
    for row in grid:
        for cell in row:
            cell.draw()

running = True
while running:
    screen.fill((0, 0, 0))
    draw_grid()
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()