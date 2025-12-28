#!/usr/bin/env python3
"""
CYBER SNAKE - A Terminal Snake Game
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
GRID_WIDTH = 40
GRID_HEIGHT = 20
INITIAL_SNAKE_LENGTH = 3
GAME_SPEED = 0.1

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

class Direction(Enum):
    UP = 0
    DOWN = 1
    LEFT = 2
    RIGHT = 3

@dataclass
class GameState:
    snake: List[Tuple[int, int]]
    direction: Direction
    food: Tuple[int, int]
    score: int
    game_over: bool
    speed: float

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key_non_blocking():
    """Get key without blocking"""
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

def spawn_food(snake: List[Tuple[int, int]]) -> Tuple[int, int]:
    """Spawn food at random location not on snake"""
    while True:
        food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if food not in snake:
            return food

def render_game(state: GameState):
    """Render the game"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔{'═' * (GRID_WIDTH * 2)}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║{Color.GREEN} CYBER SNAKE {Color.CYAN}{'─' * (GRID_WIDTH * 2 - 14)}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╠{'═' * (GRID_WIDTH * 2)}╣{Color.RESET}")
    
    # Render grid
    for y in range(GRID_HEIGHT):
        print(f"{Color.CYAN}║{Color.RESET}", end='')
        for x in range(GRID_WIDTH):
            pos = (x, y)
            if pos == state.snake[0]:  # Head
                print(f"{Color.GREEN}{Color.BOLD}██{Color.RESET}", end='')
            elif pos in state.snake:  # Body
                print(f"{Color.GREEN}▓▓{Color.RESET}", end='')
            elif pos == state.food:  # Food
                print(f"{Color.RED}●●{Color.RESET}", end='')
            else:  # Empty
                print(f"{Color.GRAY}··{Color.RESET}", end='')
        print(f"{Color.CYAN}║{Color.RESET}")
    
    print(f"{Color.BOLD}{Color.CYAN}╠{'═' * (GRID_WIDTH * 2)}╣{Color.RESET}")
    print(f"{Color.CYAN}║{Color.RESET} Score: {Color.YELLOW}{state.score:4d}{Color.RESET}  Length: {Color.GREEN}{len(state.snake):3d}{Color.RESET}  Speed: {Color.MAGENTA}{state.speed:.2f}{Color.RESET}{' ' * (GRID_WIDTH * 2 - 35)}{Color.CYAN}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╚{'═' * (GRID_WIDTH * 2)}╝{Color.RESET}")
    print(f"\n{Color.BOLD}[Arrow Keys]{Color.RESET} Move | {Color.BOLD}[Q]{Color.RESET} Quit")

def game_loop():
    """Main game loop"""
    # Initialize game
    start_x, start_y = GRID_WIDTH // 2, GRID_HEIGHT // 2
    snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
    
    state = GameState(
        snake=snake,
        direction=Direction.RIGHT,
        food=spawn_food(snake),
        score=0,
        game_over=False,
        speed=GAME_SPEED
    )
    
    last_move_time = time.time()
    
    while not state.game_over:
        render_game(state)
        
        # Handle input
        key = get_key_non_blocking()
        if key == 'q':
            return state.score
        elif key == 'UP' and state.direction != Direction.DOWN:
            state.direction = Direction.UP
        elif key == 'DOWN' and state.direction != Direction.UP:
            state.direction = Direction.DOWN
        elif key == 'LEFT' and state.direction != Direction.RIGHT:
            state.direction = Direction.LEFT
        elif key == 'RIGHT' and state.direction != Direction.LEFT:
            state.direction = Direction.RIGHT
        
        # Move snake at intervals
        current_time = time.time()
        if current_time - last_move_time >= state.speed:
            last_move_time = current_time
            
            # Calculate new head position
            head_x, head_y = state.snake[0]
            if state.direction == Direction.UP:
                head_y -= 1
            elif state.direction == Direction.DOWN:
                head_y += 1
            elif state.direction == Direction.LEFT:
                head_x -= 1
            elif state.direction == Direction.RIGHT:
                head_x += 1
            
            new_head = (head_x, head_y)
            
            # Check wall collision
            if head_x < 0 or head_x >= GRID_WIDTH or head_y < 0 or head_y >= GRID_HEIGHT:
                state.game_over = True
                continue
            
            # Check self collision
            if new_head in state.snake:
                state.game_over = True
                continue
            
            # Add new head
            state.snake.insert(0, new_head)
            
            # Check food collision
            if new_head == state.food:
                state.score += 10
                state.food = spawn_food(state.snake)
                # Increase speed slightly
                state.speed = max(0.05, state.speed - 0.005)
            else:
                # Remove tail if no food eaten
                state.snake.pop()
        
        time.sleep(0.01)
    
    # Game over screen
    clear_screen()
    print(f"\n{Color.BOLD}{Color.RED}╔{'═' * 50}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.RED}║{'GAME OVER!':^50}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.RED}╚{'═' * 50}╝{Color.RESET}\n")
    print(f"  Final Score: {Color.YELLOW}{state.score}{Color.RESET}")
    print(f"  Snake Length: {Color.GREEN}{len(state.snake)}{Color.RESET}\n")
    print("  Press any key to return...")
    
    while get_key_non_blocking() is None:
        time.sleep(0.01)
    
    return state.score

def main():
    """Entry point"""
    if os.name == 'nt':
        os.system('color')
    
    try:
        clear_screen()
        print(f"{Color.CYAN}{Color.BOLD}")
        print("  ╔═══════════════════════════════════════╗")
        print("  ║         CYBER SNAKE v1.0              ║")
        print("  ╚═══════════════════════════════════════╝")
        print(f"{Color.RESET}\n")
        print("  Eat the red food to grow!")
        print("  Don't hit walls or yourself!\n")
        print("  Press any key to start...")
        
        while get_key_non_blocking() is None:
            time.sleep(0.01)
        
        game_loop()
        
    except KeyboardInterrupt:
        print(f"\n{Color.YELLOW}Game interrupted.{Color.RESET}")
    except Exception as e:
        print(f"\n{Color.RED}Error: {e}{Color.RESET}")

if __name__ == "__main__":
    main()
