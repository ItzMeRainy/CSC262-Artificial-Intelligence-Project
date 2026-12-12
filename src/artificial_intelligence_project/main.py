import pygame
from artificial_intelligence_project.gameClock import gameClock

# ================= CONSTANTS =================
WINDOW_TITLE: str = "Placeholder Title"
FLAGS: int = 0

FPS = int
FPS_OPTIONS: tuple[FPS, ...] = (
    30,
    60,
    90,
    120,
    144,
    165,
    180,
    240,
)

RESOLUTION = tuple[int, int]
RESOLUTION_OPTIONS: tuple[RESOLUTION, ...] = (
    (1280, 720),
    (1366, 768),
    (1600, 900),
    (1920, 1080),
    (2560, 1440),
    (3840, 2160),
)
# =============================================



def main() -> None:
    pygame.init()

    # Initialize Window
    window: pygame.Surface = pygame.display.set_mode(size = RESOLUTION_OPTIONS[0], flags = FLAGS)
    pygame.display.set_caption(WINDOW_TITLE)

    # Initialize Time
    clock = gameClock()

    # Initialize In-Game Settings
    fps = 60
    ...

    # Game loop
    running: bool = True
    while running: 
        dt: float = clock.getDeltaTime(fps)

        # Events
        event: pygame.Event
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    running = False



if __name__ == "__main__":
    main()