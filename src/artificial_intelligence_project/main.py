import pygame
from artificial_intelligence_project.gameClock import gameClock
from artificial_intelligence_project.config import ConfigFileHandler

# ================= CONSTANTS =================
WINDOW_TITLE: str = "Placeholder Title"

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

    # Initialize In-Game Settings
    flags: int = 0
    configFileHandler: ConfigFileHandler = ConfigFileHandler("config.json")
    config = configFileHandler.load()

    windowWidth: int    = config["windowWidth"]
    windowHeight: int   = config["windowHeight"]
    frameRate: int      = config["frameRate"]
    flags |= pygame.FULLSCREEN if config["fullScreen"] else 0
    masterVolume: float = config["masterVolume"]
    
    # Initialize Window
    window: pygame.Surface = pygame.display.set_mode(size = (windowWidth, windowHeight), flags = flags)
    pygame.display.set_caption(WINDOW_TITLE)

    # Initialize Time
    clock: gameClock = gameClock()

    # Game loop
    running: bool = True
    while running: 
        dt: float = clock.getDeltaTime(frameRate)

        # Events
        event: pygame.Event
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    running = False



if __name__ == "__main__":
    main()