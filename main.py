# main.py
import os, pygame, time

FPS = 30
WIDTH, HEIGHT = 800, 800
ANIM_PATH = "animations"

class AnimationPlayer:
    def __init__(self, screen):
        self.screen = screen
        self.animations = {}   # 狀態名稱 -> [Surface...]
        self.current = None
        self.index = 0
        self.last_time = 0
        self.speed = 1.0       # 可調節播放速度

    def load_animation(self, name):
        folder = os.path.join(ANIM_PATH, name)
        frames = []
        for f in sorted(os.listdir(folder)):
            if f.endswith(".png"):
                img = pygame.image.load(os.path.join(folder, f)).convert_alpha()

                # ---------- Resize the PNG to fit the screen ----------
                img = pygame.transform.smoothscale(img, (WIDTH, HEIGHT))

                frames.append(img)
        self.animations[name] = frames

    def play(self, name, loop=True):
        if self.current != name:
            self.current = name
            self.index = 0
            self.loop = loop
            self.last_time = time.time()

    def update(self):
        if not self.current:
            return

        frames = self.animations[self.current]
        now = time.time()

        if now - self.last_time > (1.0 / FPS) / self.speed:
            self.index += 1
            self.last_time = now

            if self.index >= len(frames):
                if self.loop:
                    self.index = 0
                else:
                    self.index = len(frames) - 1

        frame = frames[self.index]
        self.screen.fill((0, 0, 0))
        self.screen.blit(frame, (0, 0))
        pygame.display.flip()

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    player = AnimationPlayer(screen)

    # Load all your animation folders
    for name in ["refuse", "match", "Searching"]:
        player.load_animation(name)

    state = "Searching"
    player.play(state)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_b:
                    player.play("refuse")
                elif e.key == pygame.K_m:
                    player.play("match")
                elif e.key == pygame.K_s:
                    player.play("Searching")

        player.update()

    pygame.quit()

if __name__ == "__main__":
    main()
