# Simple Pygame-based eyes display for 7" HDMI screen.
import pygame, sys, time
pygame.init()
size = (800, 480)
screen = pygame.display.set_mode(size)
clock = pygame.time.Clock()

WHITE = (255,255,255)
BLUE = (50,150,255)
BLACK = (0,0,0)

def draw_eyes(blink=False):
    screen.fill(BLACK)
    if blink:
        pygame.draw.rect(screen, BLUE, (200,230,120,10))
        pygame.draw.rect(screen, BLUE, (480,230,120,10))
    else:
        pygame.draw.circle(screen, BLUE, (260,250), 60)
        pygame.draw.circle(screen, BLUE, (540,250), 60)
    pygame.display.flip()

def main():
    blink_time = time.time()
    running = True
    while running:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False
        now = time.time()
        if now - blink_time > 4:
            draw_eyes(blink=True)
            pygame.display.flip()
            time.sleep(0.15)
            blink_time = now
        draw_eyes()
        clock.tick(30)
    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()
