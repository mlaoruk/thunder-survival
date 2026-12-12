##
#Thunder Survival — 2D Wave-Based Zombie Shooter (Pygame)
#
#Survive four escalating waves of zombies and defeat the Wave 5 Boss as Pikachu
#Shoot supply crates for power-ups (Health, Triple Shot, Faster Reload, and Shockwave) and aim for a new high score
#
#Controls:
#    Up / Down Arrows : Move Pikachu vertically
#    Space            : Fire lightning attack
#    A                : Trigger Shockwave (clears screen; disabled on Boss Wave)
#    Escape           : Return to main menu
#
#Debug / Cheats:
#  S  : Skip current wave
#
#Authors : Mark Lou + Jayden Li
#Date    : June 11, 2025
#Credits : Button class adapted from baraltech/Menu-System-PyGame;
#          Font "Press Start 2P" by Cody "CodeMan38" Boisclair (SIL OFL 1.1)
##


import pygame
import random
import os
from button import Button  # CITE FROM https://github.com/baraltech/Menu-System-PyGame/blob/main/button.py

# load assets relative to main.py directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)



# Initialize Pygame
pygame.init()

# Initialize mixer for sound
pygame.mixer.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Thunder Survival")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

# Font (Font.ttf)
def get_font(size):
    return pygame.font.Font("font.ttf", size)


# Loading the high score file
highscore_file = "high_score.txt"

# Load high score
def load_high_score():
    if os.path.exists(highscore_file):
        with open(highscore_file, "r") as file:
            return int(file.read())
    else:
        return 0

# Saving high score
def save_high_score(score):
    with open(highscore_file, "w") as file:
        file.write(str(score))



## Images
# Boss animation frames

boss_frames = [
    pygame.image.load("Images/Zombies/Boss1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/Boss2.png").convert_alpha(), 
    pygame.image.load("Images/Zombies/Boss3.png").convert_alpha()
]

#Base zombie animation frames
base_frames = [
    pygame.image.load("Images/Zombies/Base1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/Base2.png").convert_alpha()
]
# Dreads animation frames
dreads_frames = [
    pygame.image.load("Images/Zombies/Dreads1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/Dreads2.png").convert_alpha(),
    pygame.image.load("Images/Zombies/Dreads3.png").convert_alpha()
]

# Dress girl animation frames
dressgirl_frames = [
    pygame.image.load("Images/Zombies/DressGirl1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/DressGirl2.png").convert_alpha(),
    pygame.image.load("Images/Zombies/DressGirl3.png").convert_alpha()
]

# Girl animation frames
girl_frames = [
    pygame.image.load("Images/Zombies/Girl1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/Girl2.png").convert_alpha()
]

# Pink hair girl animation frames
pinkhair_frames = [
    pygame.image.load("Images/Zombies/PinkHair1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/PinkHair2.png").convert_alpha(),
    pygame.image.load("Images/Zombies/PinkHair3.png").convert_alpha()
]

# Purple pants animation frames
purplepants_frames = [
    pygame.image.load("Images/Zombies/PurplePants1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/PurplePants2.png").convert_alpha(),
    pygame.image.load("Images/Zombies/PurplePants3.png").convert_alpha()
]

# Silver girl animation frames
silvergirl_frames = [
    pygame.image.load("Images/Zombies/SilverGirl1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/SilverGirl2.png").convert_alpha(),
    pygame.image.load("Images/Zombies/SilverGirl3.png").convert_alpha()
]

# Silver hair animation frames
silverhair_frames = [
    pygame.image.load("Images/Zombies/SilverHair1.png").convert_alpha(),
    pygame.image.load("Images/Zombies/SilverHair2.png").convert_alpha(),
    pygame.image.load("Images/Zombies/SilverHair3.png").convert_alpha()
]

# Pikachu animation frames (names are pretty self explanatory)
pikawalk1 = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikawalk1.png").convert_alpha(),(50, 50))
pikawalk2 = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikawalk2.png").convert_alpha(),(50, 50))
pikawalk3 = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikawalk3.png").convert_alpha(),(50, 50))
pikawalk_frames = [pikawalk1, pikawalk2, pikawalk3]

pikattack = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikaattack.png").convert_alpha(),(50, 50))
pikadamage = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikadamage.png").convert_alpha(),(50, 50))
pikadead = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikadead.png").convert_alpha(),(50, 50))
pikathunder = pygame.transform.scale(pygame.image.load("Images/Pikachu/pikathunder.png").convert_alpha(),(30, 10))


# Crates
heal_crate = pygame.transform.scale(pygame.image.load("Images/Crates/HealCrate.png"), (40, 40))
reload_crate = pygame.transform.scale(pygame.image.load("Images/Crates/ReloadCrate.png"), (40, 40))
triple_crate = pygame.transform.scale(pygame.image.load("Images/Crates/TripleCrate.png"), (40, 40))
shockwave_crate = pygame.transform.scale(pygame.image.load("Images/Crates/ShockwaveCrate.png"), (40, 40))

# Backgrounds
MenuBackground = pygame.transform.scale(pygame.image.load("Images/Backgrounds/MenuBackground.png"), (800, 600))
controls = pygame.image.load("Images/Backgrounds/Controls.png")
WaveBackground = pygame.image.load("Images/Backgrounds/WaveBackground.png")
GameOver = pygame.image.load("Images/Backgrounds/GameOver.png")
VictoryBackground = pygame.image.load("Images/Backgrounds/VictoryBackground.png")


## Sounds/music
pygame.mixer.music.load("Sounds/Menu.mp3")
waveSound = pygame.mixer.Sound("Sounds/WaveBackground.ogg") 
thunderBackground = pygame.mixer.Sound("Sounds/ThunderBackground.ogg")
dieSound = pygame.mixer.Sound("Sounds/ZombieDeath.ogg") 
bossWave = pygame.mixer.Sound("Sounds/BossWaveBackground.ogg")
buttonClick = pygame.mixer.Sound("Sounds/ButtonClick.ogg")
loseSound = pygame.mixer.Sound("Sounds/Lose.ogg")
damageSound = pygame.mixer.Sound("Sounds/PikaCry.ogg")
crateBreak = pygame.mixer.Sound("Sounds/CrateBreak.ogg")
shockwaveSound = pygame.mixer.Sound("Sounds/ShockwaveSound.ogg")
pikaDead = pygame.mixer.Sound("Sounds/PikaDead.ogg")
victoryMusic = pygame.mixer.Sound("Sounds/VictoryMusic.mp3")

# Dedicated channels
#pygame.mixer.set_num_channels(8) #ill change this if i need more channels
wavesound_channel = pygame.mixer.Channel(0)
thunderbackground_channel = pygame.mixer.Channel(1)
bosswave_channel = pygame.mixer.Channel(2)


# Draw rectangle hitbox
def draw_rect(x, y, width, height, color):
    pygame.draw.rect(screen, color, (x, y, width, height))

##Classes
# Pikachu class with animations
class Pikachu:
    def __init__(self):
        # Position and stats
        self.x = 20
        self.y = HEIGHT - 60
        self.width = pikawalk_frames[0].get_width()
        self.height = pikawalk_frames[0].get_height()
        self.speed = 6
        self.health = 5
        self.score = 0
        self.has_shockwave = False
        self.triple_shot = False
        self.shoot_cooldown = 0

        # Animation frames
        self.walk_frames = pikawalk_frames
        self.attack_frame = pikattack
        self.damage_frame = pikadamage
        self.dead_frame = pikadead

        # Animation control
        self.anim_counter = 0
        self.current_frame = 0
        self.is_attacking = False
        self.attack_timer = 0
        self.is_shocking = False
        self.shock_timer = 0
        self.flash_counter = 0  # For damage flash effect

    # Movement/animation
    def move(self, keys):
        moved = False
        if keys[pygame.K_UP] and self.y > 125:
            self.y -= self.speed
            moved = True
        if keys[pygame.K_DOWN] and self.y < HEIGHT - self.height:
            self.y += self.speed
            moved = True
        return moved

    # Drawing/updating animations
    def draw(self):
        # Shows dead frame if dead
        if self.health <= 0:
            screen.blit(self.dead_frame, (self.x, self.y))
            return

        # Drawing shockwave if active
        if self.is_shocking and self.active_shockwave_frame < len(self.shockwave_frames):
            frame = self.shockwave_frames[self.active_shockwave_frame]

            # Center the shockwave on pikachu position
            pos_x = self.shockwave_pos[0] - frame.get_width()//2
            pos_y = self.shockwave_pos[1] - frame.get_height()//2
            screen.blit(frame, (pos_x, pos_y))

        # Attack frame
        if self.is_attacking:
            screen.blit(self.attack_frame, (self.x, self.y))
            return

        # Walking/idle frames
        idx = (self.current_frame // 10) % len(self.walk_frames)
        screen.blit(self.walk_frames[idx], (self.x, self.y))

    # Updating animation frames
    def update_animation(self, moved):
        if self.health <= 0:
            return

        # Shockwave animation
        if self.is_shocking:
            self.shock_timer += 1
            # Update the shockwave frame every 5 ticks
            if self.shock_timer % 5 == 0:
                self.active_shockwave_frame += 1
                if self.active_shockwave_frame >= len(self.shockwave_frames):
                    self.is_shocking = False
                    self.active_shockwave_frame = 0
            return

        # Attack animation
        if self.is_attacking:
            self.attack_timer += 1
            if self.attack_timer > 15:
                self.attack_timer = 0
                self.is_attacking = False
            return

        # Walking/idle animation
        if moved:
            self.anim_counter += 1
            if self.anim_counter >= len(self.walk_frames) * 10:
                self.anim_counter = 0
            self.current_frame = self.anim_counter // 10
        else:
            self.anim_counter = 0
            self.current_frame = 0

    # Get hitbox
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    # Shooting cooldown
    def update_cooldown(self):
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

    # Check if can shoot
    def can_shoot(self):
        return self.shoot_cooldown == 0

    # Shooting cooldown reset
    def reset_cooldown(self):
        self.shoot_cooldown = 15

    # Attack
    def attack(self):
        self.is_attacking = True
        self.attack_timer = 0

    # Shockwave
    def shock(self):
        self.is_shocking = True
        self.shock_timer = 0
        self.current_frame = 0

        # Shockwave animation frames
        self.shockwave_frames = [
            pygame.transform.scale(pygame.image.load("Images/Shockwave/pikashock1.png").convert_alpha(), (50, 50)),
            pygame.transform.scale(pygame.image.load("Images/Shockwave/pikashock2.png").convert_alpha(), (100, 100)),
            pygame.transform.scale(pygame.image.load("Images/Shockwave/pikashock3.png").convert_alpha(), (200, 200)),
            pygame.transform.scale(pygame.image.load("Images/Shockwave/pikashock4.png").convert_alpha(), (400, 400))
        ]

        # Shockwave position (center of player)
        self.shockwave_pos = (self.x + self.width//2, self.y + self.height//2)
        self.active_shockwave_frame = 0
        shockwaveSound.play()



# Lightning class
class Lightning:
    def __init__(self, x, y):
        self.img = pikathunder
        self.x = x
        self.y = y
        self.size = 5
        self.speed = 7

    # Make the lightning attacks move right
    def move(self):
        self.x += self.speed

    # Draw the lightning attacks
    def draw(self):
        screen.blit(self.img, (self.x, self.y))

    # Get hitbox of lightning
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)



# Enemy class
class Enemy:
    def __init__(self, frames, speed, health, anim_speed, damage):
        # Stats/animations
        self.frames = frames
        self.speed = speed
        self.health = health
        self.anim_speed = anim_speed
        self.anim_counter = anim_speed
        self.current_frame = 0
        self.damage = damage

        # Frames/Position
        first_img = frames[0]
        self.x = WIDTH + first_img.get_width()
        self.y = random.randint(100, HEIGHT - first_img.get_height())

    # Update animation
    def update(self):
        # Move left
        self.x -= self.speed
        # Animate
        self.anim_counter -= 1
        if self.anim_counter <= 0:
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.anim_counter = self.anim_speed

    # Draw zombies
    def draw(self):
        img = self.frames[self.current_frame]
        screen.blit(img, (self.x, self.y))

    # Get hitbox of zombies
    def get_rect(self):
        img = self.frames[self.current_frame]
        return pygame.Rect(self.x, self.y, img.get_width(), img.get_height())



# PowerUp class
class PowerUp:
    def __init__(self):
        # Crate positions
        self.x = 800
        self.y = random.randint(130, 560)
        self.size = 40

        # Randomly choose a powerup
        '''
        if current_wave == 5:
            self.type = random.choice(["health", "triple", "reload"])  # No shockwave

        else:
        '''
        self.type = random.choice(["health", "shockwave", "triple", "reload"])

        if self.type == "health":
            self.crate = heal_crate
        elif self.type == "shockwave":
            self.crate = shockwave_crate
        elif self.type == "triple":
            self.crate = triple_crate
        else:
            self.crate = reload_crate

    # Make the crates move left
    def move(self):
        self.x -= 2

    # Draw the crates
    def draw(self):
        screen.blit(self.crate, (self.x, self.y))

    # Get hitbox of crates
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)



# Game class
class Game:
    def __init__(self):
        self.player = Pikachu()
        self.bullets = []
        self.enemies = []
        self.powerups = []
        self.spawn_timer = 0
        self.powerup_timer = 0
        self.wave = 1
        self.wave_start_time = 0
        self.wave_duration = 20000  # Each wave is 20 seconds
        self.boss_spawned = False
        #Cheat message
        self.cheat_message = ""
        self.cheat_message_timer = 0

        # Game state
        self.state = "menu"
        self.running = True

        # Load high score
        self.high_score = load_high_score()

    # Run the game and main game loop
    def run(self):
        while self.running:
            if self.state == "menu":
                self.menu_screen()
            elif self.state == "info":
                self.info_screen()
            elif self.state == "play":
                self.game_screen()

            # Update display and set fps
            pygame.display.update()
            clock.tick(60)
        pygame.quit() # Quit pygame if running is false

    # Menu screen
    def menu_screen(self):
        screen.blit(MenuBackground, (0, 0))

        # play menu music only if its not playing
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play(-1) 

        # Mouse position
        MENU_MOUSE_POS = pygame.mouse.get_pos()

        # Title text
        MENU_TEXT = get_font(47).render("Thunder Survival", True, "#b68f40")
        MENU_RECT = MENU_TEXT.get_rect(center=(WIDTH//2, 100)) 
        screen.blit(MENU_TEXT, MENU_RECT)  

        # Buttons
        PLAY_BUTTON = Button(None, (405, 230), "PLAY", get_font(50), "#000000", "White")
        INFO_BUTTON = Button(None, (405, 363), "INFO", get_font(50), "#000000", "White")
        QUIT_BUTTON = Button(None, (405, 495), "QUIT", get_font(50), "#000000", "White")

        # Put buttons on the screen and also change color if mouse is hovering over them
        for button in [PLAY_BUTTON, INFO_BUTTON, QUIT_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(screen)

        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    buttonClick.play()
                    self.state = "play"
                elif INFO_BUTTON.checkForInput(MENU_MOUSE_POS):
                    buttonClick.play()
                    self.state = "info"
                elif QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    self.running = False

    # Info screen
    def info_screen(self):
        screen.blit(controls, (0, 0))

        # Mouse position
        INFO_MOUSE_POS = pygame.mouse.get_pos()

        # Back button
        INFO_BACK = Button(None, (60, 543), "BACK", get_font(15), "Black", "White")
        INFO_BACK.changeColor(INFO_MOUSE_POS)
        INFO_BACK.update(screen)

        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if INFO_BACK.checkForInput(INFO_MOUSE_POS):
                    buttonClick.play()
                    self.state = "menu"

    # Game screen
    def game_screen(self):
        pygame.mixer.music.stop() # Stops the menu music if its playing


        # Play wave and thunder background music if channel is not in use
        if not wavesound_channel.get_busy():
            wavesound_channel.play(waveSound)
        if not thunderbackground_channel.get_busy():
            thunderbackground_channel.play(thunderBackground)

        # Background
        screen.blit(WaveBackground, (0, 0))

        # Get keys pressed
        keys = pygame.key.get_pressed()

        # Start wave timer if not already started
        if self.wave_start_time == 0:
            self.wave_start_time = pygame.time.get_ticks()

        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # This is like a game pause button basically and sends you back to the menu (escape)
                    buttonClick.play()
                    self.state = "menu"
                    thunderBackground.stop()
                    waveSound.stop()
                    bossWave.stop()

                # Shockwave ability
                elif event.key == pygame.K_a and self.player.has_shockwave:
                    if self.wave != 5:
                        shockwaveSound.play()
                        self.player.shock()
                        self.enemies.clear()
                        self.player.has_shockwave = False

                # Press "S" to skip wave
                elif event.key == pygame.K_s:
                    buttonClick.play()
                    # Skips wave and checks if at max wave already
                    if self.wave < 5:
                        self.wave += 1
                        self.wave_start_time = pygame.time.get_ticks()
                        self.cheat_message = "Wave skipped"
                        self.cheat_message_timer = 60
                    elif self.wave == 5:
                        self.enemies.clear()
                    else:
                        self.cheat_message = "Max wave reached"
                        self.cheat_message_timer = 60

        # Pikachu movement/animation
        moved = self.player.move(keys)
        self.player.update_cooldown()
        self.player.update_animation(moved)
        self.player.draw()

        # Shooting bullets
        if keys[pygame.K_SPACE] and self.player.can_shoot():
            bullet_x = self.player.x + self.player.width
            bullet_y = self.player.y + self.player.height // 2
            self.player.reset_cooldown()

            # Triple shot ability
            if self.player.triple_shot:
                self.bullets.append(Lightning(bullet_x, bullet_y - 5))
                self.bullets.append(Lightning(bullet_x, bullet_y + 5))
                self.player.attack()
            else:
                # Normal attack
                self.bullets.append(Lightning(bullet_x, bullet_y))
                self.player.attack()

        # Update and draw bullets
        bullets_to_remove = []
        for bullet in self.bullets[:]:
            bullet.move()
            bullet.draw()
            remove_bullet = False

            # Remove bullet if it goes off screen
            if bullet.x > WIDTH:
                remove_bullet = True

            # Collision between bullets and enemies
            for enemy in self.enemies[:]:
                if bullet.get_rect().colliderect(enemy.get_rect()):
                    remove_bullet = True
                    enemy.health -= 1
                    if enemy.health <= 0:
                        self.enemies.remove(enemy)
                        dieSound.play()
                        self.player.score += 1

            # Adds bullet to remove list if it hits an enemy
            if remove_bullet and bullet not in bullets_to_remove:
                bullets_to_remove.append(bullet)

        # Remove the bullets in the list
        for bullet in bullets_to_remove:
            if bullet in self.bullets:
                self.bullets.remove(bullet)

        # Get current time
        current_time = pygame.time.get_ticks()

        # Wave progression
        if current_time - self.wave_start_time >= self.wave_duration and self.wave < 5:
            self.wave += 1
            self.wave_start_time = current_time
            self.spawn_timer = 0
            print(f"Wave {self.wave} started")

        # Victory screen!!!
        elif self.wave > 5 and len(self.enemies) == 0:
            self.victory_screen()

        # Enemies spawning per wave
        self.spawn_timer += 1

        # All the waves, each wave gets harder and harder with more variants
        # Order of the zombie parameter: frames, speed, health, anim_speed, damage
        if self.wave == 1:
            if self.spawn_timer > 100:
                self.enemies.append(Enemy(base_frames, 1, 1, 10, 1))
                self.enemies.append(Enemy(dreads_frames, 2, 2, 10, 2))
                self.spawn_timer = 0

        elif self.wave == 2:
            if self.spawn_timer > 110:
                self.enemies.append(Enemy(base_frames, 1, 1, 10, 1))
                self.enemies.append(Enemy(dreads_frames, 2, 2, 10, 2))
                self.enemies.append(Enemy(dressgirl_frames, 2, 3, 10, 1))
                self.enemies.append(Enemy(girl_frames, 3, 3, 10, 1))
                self.spawn_timer = 0

        elif self.wave == 3:
            if self.spawn_timer > 120:
                self.enemies.append(Enemy(base_frames, 1, 1, 10, 1))
                self.enemies.append(Enemy(dreads_frames, 2, 2, 10, 2))
                self.enemies.append(Enemy(dressgirl_frames, 2, 3, 10, 1))
                self.enemies.append(Enemy(girl_frames, 3, 3, 10, 1))
                self.enemies.append(Enemy(pinkhair_frames, 1.5, 2, 10, 1))
                self.enemies.append(Enemy(purplepants_frames, 2, 2, 10, 1))
                self.spawn_timer = 0

        elif self.wave == 4:
            if self.spawn_timer == 140:
                self.enemies.append(Enemy(base_frames, 1, 1, 10, 1))
                self.enemies.append(Enemy(dreads_frames, 2, 2, 10, 2))
                self.enemies.append(Enemy(dressgirl_frames, 2, 3, 10, 1))
                self.enemies.append(Enemy(girl_frames, 3, 3, 10, 1))

            # I split it up into 2 parts to stop them from all spawning at the same time
            elif self.spawn_timer == 280:
                self.enemies.append(Enemy(pinkhair_frames, 1.5, 2, 10, 1))
                self.enemies.append(Enemy(purplepants_frames, 2, 2, 10, 1))
                self.enemies.append(Enemy(silvergirl_frames, 3, 3, 10, 2))
                self.enemies.append(Enemy(silverhair_frames, 3, 3, 10, 2))
                self.spawn_timer = 0

        # Boss wave
        elif self.wave == 5:
            
            # Disable shockwave
            self.player.has_shockwave = False

            # Boss wave music
            if not bosswave_channel.get_busy():
                bosswave_channel.play(bossWave)
                waveSound.stop()


            if self.spawn_timer > 200 and self.boss_spawned == False:
                self.enemies.append(Enemy(boss_frames, 1, 75, 2, 100))               
                self.spawn_timer = 0
                self.wave += 1
                self.boss_spawned = True



        # Update and draw enemies
        for enemy in self.enemies[:]:
            enemy.update()
            enemy.draw()

            # Remove enemy if it goes off screen or hits pikachu
            if enemy.x + enemy.frames[0].get_width() < 0 or enemy.get_rect().colliderect(self.player.get_rect()):
                self.player.health -= enemy.damage
                damageSound.play()
                self.enemies.remove(enemy)

        # Spawn powerups
        self.powerup_timer += 1
        if self.powerup_timer > 350:
            self.powerups.append(PowerUp())
            self.powerup_timer = 0

        # Update and draw power-ups and collect on collision
        powerups_to_remove = []
        bullets_to_delete = []

        # Update and draw power-ups
        for powerup in self.powerups:
            powerup.draw()
            powerup.move()

            # Remove powerup if it goes off screen
            if powerup.x > WIDTH and powerup not in powerups_to_remove:
                powerups_to_remove.append(powerup)

            # Check collision with bullets
            for bullet in self.bullets:
                if bullet.get_rect().colliderect(powerup.get_rect()):
                    crateBreak.play()
                    # Apply powerup effects
                    if powerup.type == "health":
                        self.player.health += 1
                    elif powerup.type == "shockwave":
                        self.player.has_shockwave = True
                    elif powerup.type == "triple":
                        self.player.triple_shot = True
                    elif powerup.type == "reload":
                        self.player.shoot_cooldown = max(5, self.player.shoot_cooldown - 3)

                    # Remove powerups and bullets after collision
                    if powerup not in powerups_to_remove:
                        powerups_to_remove.append(powerup)
                    if bullet not in bullets_to_delete:
                        bullets_to_delete.append(bullet)

        # Remove marked powerups and bullets after the loop
        for powerup in powerups_to_remove:
            if powerup in self.powerups:
                self.powerups.remove(powerup)

        # Remove marked bullets after the loop
        for bullet in bullets_to_delete:
            if bullet in self.bullets:
                self.bullets.remove(bullet)

        # Health, score, wave, and shockwave hud
        health_text = get_font(20).render(f"Health: {self.player.health}", True, RED)
        score_text  = get_font(20).render(f"Score: {self.player.score}", True, BLUE)
        wave_text  = get_font(20).render(f"Wave: {self.wave}", True, WHITE)
        shockwave_text  = get_font(15).render(f"Shockwave Ready", True, GREEN)
        screen.blit(health_text, (10, 10))
        screen.blit(score_text, (10, 40))
        screen.blit(wave_text, (650, 10))

        # Shockwave text shows only if they have it
        if self.player.has_shockwave:
            screen.blit(shockwave_text, (300, 10))

        # Show skip message for 1 second
        if self.cheat_message_timer > 0:
            skipwave_text = get_font(20).render(self.cheat_message, True, YELLOW)
            screen.blit(skipwave_text, (WIDTH // 2 - skipwave_text.get_width() // 2, 50))
            self.cheat_message_timer -= 1

        # Game Over if health <= 0
        if self.player.health <= 0:
            bossWave.stop()
            waveSound.stop()
            thunderBackground.stop()
            pikaDead.play() 
            pygame.time.delay(500) 
            loseSound.play()

            # Check and update high score
            if self.player.score > self.high_score:
                self.high_score = self.player.score
                save_high_score(self.high_score)

            # Game over screen/text
            screen.blit(GameOver, (0, 0))
            score_text = get_font(30).render(f"Score: {self.player.score}", True, WHITE)
            highscore_text = get_font(30).render(f"High Score: {self.high_score}", True, WHITE)
            screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 470))
            screen.blit(highscore_text, (WIDTH // 2 - highscore_text.get_width() // 2, 520))

            # Update display and delay 5 seconds
            pygame.display.update()
            pygame.time.delay(5000)

            # Reset everything and go back to menu
            self.player = Pikachu()
            self.bullets = []
            self.enemies = []
            self.powerups = []
            self.spawn_timer = 0
            self.powerup_timer = 0
            self.wave = 1
            self.wave_start_time = 0
            self.state = "menu"

    # Victory screen
    def victory_screen(self):
        waveSound.stop()
        thunderBackground.stop()
        victoryMusic.play(-1)

        screen.blit(VictoryBackground, (0, 0))

        # Score text
        score_text = get_font(30).render(f"Final Score: {self.player.score}", True, WHITE)
        screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 300))

        # Highscore text (checks if player beat their high score from the file)
        if self.player.score > self.high_score:
            new_high_text = get_font(30).render("NEW HIGH SCORE!", True, GREEN)
            screen.blit(new_high_text, (WIDTH//2 - new_high_text.get_width()//2, 350))
            self.high_score = self.player.score
            save_high_score(self.high_score)
        else:
            highscore_text = get_font(30).render(f"High Score: {self.high_score}", True, WHITE)
            screen.blit(highscore_text, (WIDTH//2 - highscore_text.get_width()//2, 350))

        # Continue text
        continue_text = get_font(20).render("Press any key to return to menu", True, RED)

        # Update display
        pygame.display.update()

        # Added a delay since i keep accidentally clicking off
        delay = 2000  # 2 second delay
        start_time = pygame.time.get_ticks()

        # Wait for key press
        waiting = True
        while waiting:
            # Check if the delay has passed
            current_time = pygame.time.get_ticks()
            elapsed = current_time - start_time

            # Show continue text after the delay
            if elapsed >= delay:
                screen.blit(continue_text, (WIDTH//2 - continue_text.get_width()//2, 450))
                pygame.display.update()

            # Check for events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                    self.running = False
                elif (event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN) and elapsed >= delay:
                    waiting = False

        # Reset everything and go back to menu
        victoryMusic.stop()
        self.player = Pikachu()
        self.bullets = []
        self.enemies = []
        self.powerups = []
        self.spawn_timer = 0
        self.powerup_timer = 0
        self.wave = 1
        self.wave_start_time = 0
        self.state = "menu"



# Run the game
if __name__ == "__main__":
    game = Game()
    game.run()