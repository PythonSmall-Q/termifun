#!/usr/bin/env python3
"""
DUNGEON QUEST - A Terminal Dungeon Crawler
Part of the TermiFun Collection
"""

import os
import sys
import time
import random
import msvcrt
from enum import Enum
from dataclasses import dataclass
from typing import List, Tuple

# ===== CONSTANTS =====
GRID_SIZE = 15
VIEW_RANGE = 10

# ===== COLOR CODES =====
class Color:
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    BOLD = '\033[1m'

class TileType(Enum):
    EMPTY = 0
    WALL = 1
    PLAYER = 2
    ENEMY = 3
    TREASURE = 4
    POTION = 5
    EXIT = 6

@dataclass
class Entity:
    x: int
    y: int
    hp: int
    max_hp: int
    attack: int
    defense: int

@dataclass
class GameState:
    grid: List[List[int]]
    player: Entity
    enemies: List[Entity]
    floor: int
    gold: int
    game_over: bool
    victory: bool

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    """Get single keypress"""
    if msvcrt.kbhit():
        key = msvcrt.getch()
        if key == b'\xe0' or key == b'\x00':
            key = msvcrt.getch()
            if key == b'H': return 'UP'
            elif key == b'P': return 'DOWN'
            elif key == b'K': return 'LEFT'
            elif key == b'M': return 'RIGHT'
        else:
            return key.decode('utf-8').lower()
    return None

def generate_dungeon(floor: int) -> Tuple[List[List[int]], int, int, int, int]:
    """Generate random dungeon"""
    grid = [[TileType.WALL.value for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    
    # Create rooms
    rooms = []
    for _ in range(random.randint(4, 7)):
        room_w = random.randint(3, 6)
        room_h = random.randint(3, 6)
        room_x = random.randint(1, GRID_SIZE - room_w - 1)
        room_y = random.randint(1, GRID_SIZE - room_h - 1)
        
        # Carve room
        for y in range(room_y, room_y + room_h):
            for x in range(room_x, room_x + room_w):
                grid[y][x] = TileType.EMPTY.value
        
        rooms.append((room_x + room_w // 2, room_y + room_h // 2))
    
    # Connect rooms
    for i in range(len(rooms) - 1):
        x1, y1 = rooms[i]
        x2, y2 = rooms[i + 1]
        
        # Horizontal corridor
        for x in range(min(x1, x2), max(x1, x2) + 1):
            grid[y1][x] = TileType.EMPTY.value
        
        # Vertical corridor
        for y in range(min(y1, y2), max(y1, y2) + 1):
            grid[y][x2] = TileType.EMPTY.value
    
    # Place player in first room
    player_x, player_y = rooms[0]
    
    # Place exit in last room
    exit_x, exit_y = rooms[-1]
    grid[exit_y][exit_x] = TileType.EXIT.value
    
    # Place treasures and potions
    for _ in range(floor + 2):
        while True:
            x, y = random.randint(1, GRID_SIZE - 2), random.randint(1, GRID_SIZE - 2)
            if grid[y][x] == TileType.EMPTY.value:
                grid[y][x] = random.choice([TileType.TREASURE.value, TileType.POTION.value])
                break
    
    return grid, player_x, player_y, exit_x, exit_y

def generate_enemies(floor: int, player_x: int, player_y: int) -> List[Entity]:
    """Generate enemies for the floor"""
    enemies = []
    num_enemies = 3 + floor
    
    for _ in range(num_enemies):
        while True:
            x = random.randint(1, GRID_SIZE - 2)
            y = random.randint(1, GRID_SIZE - 2)
            # Don't spawn too close to player
            if abs(x - player_x) + abs(y - player_y) > 5:
                hp = 20 + floor * 5
                enemy = Entity(x, y, hp, hp, 5 + floor * 2, floor)
                enemies.append(enemy)
                break
    
    return enemies

def render_game(state: GameState):
    """Render the game"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.YELLOW}╔{'═' * 62}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.YELLOW}║{Color.GREEN} DUNGEON QUEST {Color.YELLOW}{'─' * 47}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.YELLOW}╠{'═' * 62}╣{Color.RESET}")
    
    # Stats
    hp_bar = '█' * (state.player.hp * 20 // state.player.max_hp) + '░' * (20 - state.player.hp * 20 // state.player.max_hp)
    print(f"{Color.YELLOW}║{Color.RESET} HP: [{Color.GREEN}{hp_bar}{Color.RESET}] {state.player.hp}/{state.player.max_hp}  Floor: {Color.CYAN}{state.floor}{Color.RESET}  Gold: {Color.YELLOW}{state.gold}{Color.RESET}{' ' * (20 - len(str(state.gold)))}{Color.YELLOW}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.YELLOW}╠{'═' * 62}╣{Color.RESET}")
    
    # Render visible area
    for y in range(max(0, state.player.y - VIEW_RANGE), min(GRID_SIZE, state.player.y + VIEW_RANGE + 1)):
        print(f"{Color.YELLOW}║{Color.RESET} ", end='')
        for x in range(max(0, state.player.x - VIEW_RANGE), min(GRID_SIZE, state.player.x + VIEW_RANGE + 1)):
            if x == state.player.x and y == state.player.y:
                print(f"{Color.GREEN}{Color.BOLD}@{Color.RESET} ", end='')
            elif any(e.x == x and e.y == y and e.hp > 0 for e in state.enemies):
                print(f"{Color.RED}E{Color.RESET} ", end='')
            elif state.grid[y][x] == TileType.WALL.value:
                print(f"{Color.GRAY}#{Color.RESET} ", end='')
            elif state.grid[y][x] == TileType.TREASURE.value:
                print(f"{Color.YELLOW}${Color.RESET} ", end='')
            elif state.grid[y][x] == TileType.POTION.value:
                print(f"{Color.MAGENTA}!{Color.RESET} ", end='')
            elif state.grid[y][x] == TileType.EXIT.value:
                print(f"{Color.CYAN}>{Color.RESET} ", end='')
            else:
                print(f"{Color.GRAY}·{Color.RESET} ", end='')
        print(f" {Color.YELLOW}║{Color.RESET}")
    
    print(f"{Color.BOLD}{Color.YELLOW}╠{'═' * 62}╣{Color.RESET}")
    print(f"{Color.YELLOW}║{Color.RESET} ATK: {Color.RED}{state.player.attack}{Color.RESET}  DEF: {Color.BLUE}{state.player.defense}{Color.RESET}  Enemies: {Color.RED}{sum(1 for e in state.enemies if e.hp > 0)}{Color.RESET}{' ' * 30}{Color.YELLOW}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.YELLOW}╚{'═' * 62}╝{Color.RESET}")
    print(f"\n{Color.BOLD}[W][A][S][D]{Color.RESET} Move | {Color.BOLD}[Q]{Color.RESET} Quit")

def combat(player: Entity, enemy: Entity) -> str:
    """Execute combat"""
    # Player attacks
    player_dmg = max(1, player.attack - enemy.defense)
    enemy.hp -= player_dmg
    
    result = f"You hit enemy for {player_dmg} damage!"
    
    if enemy.hp <= 0:
        result += f"\n{Color.GREEN}Enemy defeated!{Color.RESET}"
        return result
    
    # Enemy counter-attacks
    enemy_dmg = max(1, enemy.attack - player.defense)
    player.hp -= enemy_dmg
    result += f"\nEnemy hits you for {enemy_dmg} damage!"
    
    if player.hp <= 0:
        result += f"\n{Color.RED}You died!{Color.RESET}"
    
    return result

def game_loop():
    """Main game loop"""
    # Initialize
    floor = 1
    gold = 0
    player = Entity(0, 0, 100, 100, 10, 5)
    
    while True:
        # Generate new floor
        grid, player.x, player.y, exit_x, exit_y = generate_dungeon(floor)
        enemies = generate_enemies(floor, player.x, player.y)
        
        state = GameState(grid, player, enemies, floor, gold, False, False)
        message = ""
        
        while not state.game_over and not state.victory:
            render_game(state)
            
            if message:
                print(f"\n{message}")
                message = ""
            
            key = get_key()
            
            new_x, new_y = player.x, player.y
            
            if key == 'w':
                new_y -= 1
            elif key == 's':
                new_y += 1
            elif key == 'a':
                new_x -= 1
            elif key == 'd':
                new_x += 1
            elif key == 'q':
                return gold
            
            # Check if move is valid
            if 0 <= new_x < GRID_SIZE and 0 <= new_y < GRID_SIZE:
                # Check wall
                if grid[new_y][new_x] != TileType.WALL.value:
                    # Check enemy
                    enemy_at_pos = None
                    for enemy in enemies:
                        if enemy.x == new_x and enemy.y == new_y and enemy.hp > 0:
                            enemy_at_pos = enemy
                            break
                    
                    if enemy_at_pos:
                        message = combat(player, enemy_at_pos)
                        if player.hp <= 0:
                            state.game_over = True
                        time.sleep(1)
                    else:
                        player.x, player.y = new_x, new_y
                        
                        # Check for pickups
                        if grid[new_y][new_x] == TileType.TREASURE.value:
                            gold_found = random.randint(10, 30) * floor
                            state.gold += gold_found
                            gold = state.gold
                            grid[new_y][new_x] = TileType.EMPTY.value
                            message = f"{Color.YELLOW}Found {gold_found} gold!{Color.RESET}"
                            time.sleep(0.5)
                        elif grid[new_y][new_x] == TileType.POTION.value:
                            heal = random.randint(20, 40)
                            player.hp = min(player.max_hp, player.hp + heal)
                            grid[new_y][new_x] = TileType.EMPTY.value
                            message = f"{Color.MAGENTA}Healed {heal} HP!{Color.RESET}"
                            time.sleep(0.5)
                        elif grid[new_y][new_x] == TileType.EXIT.value:
                            floor += 1
                            if floor > 10:
                                state.victory = True
                            else:
                                player.max_hp += 10
                                player.hp = player.max_hp
                                player.attack += 2
                                player.defense += 1
                                message = f"{Color.CYAN}Descended to floor {floor}!{Color.RESET}"
                                break
                        
                        # Move enemies
                        for enemy in enemies:
                            if enemy.hp > 0:
                                # Simple AI: move toward player
                                if abs(enemy.x - player.x) + abs(enemy.y - player.y) < 5:
                                    dx = 1 if enemy.x < player.x else -1 if enemy.x > player.x else 0
                                    dy = 1 if enemy.y < player.y else -1 if enemy.y > player.y else 0
                                    
                                    new_ex = enemy.x + (dx if random.random() < 0.5 else 0)
                                    new_ey = enemy.y + (dy if random.random() < 0.5 else 0)
                                    
                                    if (0 <= new_ex < GRID_SIZE and 0 <= new_ey < GRID_SIZE and 
                                        grid[new_ey][new_ex] != TileType.WALL.value and
                                        (new_ex != player.x or new_ey != player.y) and
                                        not any(e.x == new_ex and e.y == new_ey for e in enemies)):
                                        enemy.x, enemy.y = new_ex, new_ey
            
            time.sleep(0.05)
        
        if state.game_over or state.victory:
            break
    
    # End screen
    clear_screen()
    print(f"\n{Color.BOLD}{'═' * 60}{Color.RESET}\n")
    
    if state.victory:
        print(f"{Color.GREEN}{Color.BOLD}          ✓ DUNGEON CONQUERED!{Color.RESET}")
        print(f"\n{Color.CYAN}You've cleared all 10 floors of the dungeon!{Color.RESET}")
    else:
        print(f"{Color.RED}{Color.BOLD}              ✗ YOU DIED{Color.RESET}")
        print(f"\n{Color.YELLOW}You fell on floor {floor} of the dungeon.{Color.RESET}")
    
    print(f"\n{Color.BOLD}{'─' * 60}{Color.RESET}")
    print(f"  Final Floor:  {floor}")
    print(f"  Gold Collected:  {gold}")
    print(f"{Color.BOLD}{'═' * 60}{Color.RESET}\n")
    print("Press any key to return...")
    
    while get_key() is None:
        time.sleep(0.01)
    
    return gold

def main():
    """Entry point"""
    if os.name == 'nt':
        os.system('color')
    
    try:
        clear_screen()
        print(f"{Color.YELLOW}{Color.BOLD}")
        print("  ╔═══════════════════════════════════════╗")
        print("  ║       DUNGEON QUEST v1.0              ║")
        print("  ╚═══════════════════════════════════════╝")
        print(f"{Color.RESET}\n")
        print("  Explore the dungeon, fight enemies!")
        print(f"  @ = You  {Color.RED}E{Color.RESET} = Enemy  {Color.YELLOW}${Color.RESET} = Gold")
        print(f"  {Color.MAGENTA}!{Color.RESET} = Potion  {Color.CYAN}>{Color.RESET} = Exit  {Color.GRAY}#{Color.RESET} = Wall\n")
        print("  Press any key to start...")
        
        while get_key() is None:
            time.sleep(0.01)
        
        game_loop()
        
    except KeyboardInterrupt:
        print(f"\n{Color.YELLOW}Game interrupted.{Color.RESET}")
    except Exception as e:
        print(f"\n{Color.RED}Error: {e}{Color.RESET}")

if __name__ == "__main__":
    main()
