import pygame, math, sys
pygame.init()

# --- Fönster och bana ---
w, h = 800, 600
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("Line Follower – två motorer")
clock = pygame.time.Clock()
screen.fill((255, 255, 255))

# Rita en slinga (svart väg)
path = [(100,500), (200,400), (300,450), (400,350),
        (500,400), (600,300), (700,350)]
pygame.draw.lines(screen, (0,0,0), False, path, 20)
track = screen.copy()

# --- Robotens tillstånd ---
x, y, a = 100, 500, 0
v_base = 2.0          # grundhastighet
wheel_dist = 25       # avstånd mellan hjulen (pixlar)

def read_sensor(px, py):
    if 0 <= px < w and 0 <= py < h:
        return 1 if track.get_at((int(px), int(py)))[0] < 100 else 0
    return 0

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()

    # --- sensorer ---
    s_off = 15; f_off = 20
    sensors = []
    for d in [-s_off, 0, s_off]:
        sx = x + f_off*math.cos(a) - d*math.sin(a)
        sy = y + f_off*math.sin(a) + d*math.cos(a)
        sensors.append((sx, sy, read_sensor(sx, sy)))

    left, mid, right = [s[2] for s in sensors]

    # --- regulator ---
    # error: -1 = linje till vänster, +1 = linje till höger
    error = (right - left) + 0.5*(mid - 0.5)
    Kp = 1.9
    correction = Kp * error

    # motorhastigheter
    vL = v_base - correction
    vR = v_base + correction

    # differentialdrift
    v = (vR + vL) / 2
    omega = (vR - vL) / wheel_dist

    # uppdatera position
    x += v * math.cos(a)
    y += v * math.sin(a)
    a += omega

    # Rita
    screen.blit(track, (0, 0))
    pygame.draw.circle(screen, (0,200,0), (int(x), int(y)), 8)
    for sx, sy, s in sensors:
        c = (255,0,0) if s else (0,0,255)
        pygame.draw.circle(screen, c, (int(sx), int(sy)), 3)
    pygame.display.flip()
    clock.tick(60)
