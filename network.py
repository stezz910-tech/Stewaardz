import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Set up the screen for mobile (full screen)
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Colors and Settings
BG_COLOR = (10, 10, 15)      # Deep dark blue/black
NODE_COLOR = (200, 200, 255)  # Light blue nodes
LINE_COLOR = (100, 100, 150)  # Faded blue lines
NUM_NODES = 60                # Number of dots
MAX_DIST = 200                # Distance to draw a line

class Node:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.radius = 4

    def move(self):
        self.x += self.vx
        self.y += self.vy
        
        # Bounce off walls
        if self.x <= 0 or self.x >= WIDTH: self.vx *= -1
        if self.y <= 0 or self.y >= HEIGHT: self.vy *= -1

    def draw(self):
        pygame.draw.circle(screen, NODE_COLOR, (int(self.x), int(self.y)), self.radius)

# Create nodes
nodes = [Node() for _ in range(NUM_NODES)]

running = True
clock = pygame.time.Clock()

while running:
    screen.fill(BG_COLOR)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move and Draw Connections
    for i in range(len(nodes)):
        nodes[i].move()
        
        # Check distance between nodes
        for j in range(i + 1, len(nodes)):
            dist = math.hypot(nodes[i].x - nodes[j].x, nodes[i].y - nodes[j].y)
            
            if dist < MAX_DIST:
                # Fade the line based on distance
                alpha = int(255 * (1 - dist / MAX_DIST))
                pygame.draw.line(screen, LINE_COLOR, 
                                 (nodes[i].x, nodes[i].y), 
                                 (nodes[j].x, nodes[j].y), 1)

        nodes[i].draw()

    pygame.display.flip()
    clock.tick(60) # 60 FPS for smooth motion

pygame.quit()