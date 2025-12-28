#!/usr/bin/env python3
"""
NETRUNNER - A Terminal Hacking Roguelike
Part of the TermiFun Collection
"""

import os
import sys
import random
import json
import time
import msvcrt
from enum import Enum
from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Optional
from copy import deepcopy

# ===== CONSTANTS =====

GRID_WIDTH = 20
GRID_HEIGHT = 20
MAX_TRACE = 100
MAX_HP = 100

# ===== COLOR CODES =====

class Color:
    """ANSI color codes for terminal output"""
    RESET = '\033[0m'
    BLACK = '\033[30m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    BOLD = '\033[1m'
    DIM = '\033[2m'

# ===== ENUMS =====

class NodeType(Enum):
    EMPTY = 0
    START = 1
    DATA = 2
    ICE = 3
    FIREWALL = 4
    PORT = 5
    CORE = 6
    MYSTERY = 7
    UPGRADE = 8

class ICEType(Enum):
    SENTINEL = 1
    TRACKER = 2
    HUNTER_KILLER = 3
    SCRAMBLER = 4
    BLACKICE = 5

class CombatAction(Enum):
    ATTACK = 1
    EXPLOIT = 2
    STEALTH = 3
    DEFEND = 4
    RETREAT = 5

# ===== DATA CLASSES =====

@dataclass
class PlayerStats:
    """Player character statistics"""
    hp: int = 100
    max_hp: int = 100
    trace: int = 0
    stealth_points: int = 100
    max_stealth: int = 100
    data_collected: int = 0
    
    intrusion: int = 5
    stealth: int = 5
    bandwidth: int = 5
    firewall: int = 5
    processing: int = 5
    
    level: int = 1
    exp: int = 0

@dataclass
class Node:
    """Grid node"""
    type: NodeType
    x: int
    y: int
    visited: bool = False
    data_value: int = 0
    ice_type: Optional[ICEType] = None
    ice_hp: int = 0
    connections: List[Tuple[int, int]] = field(default_factory=list)

@dataclass
class ICE:
    """ICE enemy"""
    type: ICEType
    hp: int
    max_hp: int
    damage: int
    defense: int
    trace_increase: int

@dataclass
class GameState:
    """Main game state"""
    player: PlayerStats
    grid: List[List[Node]]
    player_x: int
    player_y: int
    current_level: int = 1
    game_over: bool = False
    victory: bool = False
    message_log: List[str] = field(default_factory=list)
    inventory: List[str] = field(default_factory=list)
    unlocks: List[str] = field(default_factory=list)

# ===== UTILITY FUNCTIONS =====

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    """Get single keypress (Windows)"""
    if msvcrt.kbhit():
        key = msvcrt.getch()
        if key == b'\xe0' or key == b'\x00':  # Arrow keys
            key = msvcrt.getch()
            if key == b'H': return 'UP'
            elif key == b'P': return 'DOWN'
            elif key == b'K': return 'LEFT'
            elif key == b'M': return 'RIGHT'
        else:
            return key.decode('utf-8').lower()
    return None

def progress_bar(value: int, max_value: int, width: int = 10, filled: str = '█', empty: str = '░') -> str:
    """Create a progress bar"""
    filled_width = int(width * value / max_value)
    return filled * filled_width + empty * (width - filled_width)

def add_message(state: GameState, message: str):
    """Add message to log"""
    state.message_log.append(message)
    if len(state.message_log) > 5:
        state.message_log.pop(0)

# ===== PROCEDURAL GENERATION =====

def generate_level(level_num: int) -> Tuple[List[List[Node]], int, int]:
    """Generate a procedurally generated level"""
    grid = [[Node(NodeType.EMPTY, x, y) for x in range(GRID_WIDTH)] for y in range(GRID_HEIGHT)]
    
    # Place start node
    start_x, start_y = GRID_WIDTH // 2, GRID_HEIGHT // 2
    grid[start_y][start_x] = Node(NodeType.START, start_x, start_y, visited=True)
    
    # Calculate node counts based on level
    difficulty = min(level_num / 15.0, 1.0)
    num_data = random.randint(5, 10)
    num_ice = int(3 + level_num * 0.5)
    num_firewalls = random.randint(2, 4)
    num_mystery = random.randint(1, 3)
    num_upgrade = 1 if random.random() < 0.3 else 0
    
    # Place core node (objective)
    while True:
        core_x, core_y = random.randint(2, GRID_WIDTH - 3), random.randint(2, GRID_HEIGHT - 3)
        if abs(core_x - start_x) + abs(core_y - start_y) > 10:
            grid[core_y][core_x] = Node(NodeType.CORE, core_x, core_y)
            break
    
    # Place other nodes randomly
    def place_nodes(node_type: NodeType, count: int, **kwargs):
        placed = 0
        attempts = 0
        while placed < count and attempts < 100:
            x, y = random.randint(1, GRID_WIDTH - 2), random.randint(1, GRID_HEIGHT - 2)
            if grid[y][x].type == NodeType.EMPTY:
                grid[y][x] = Node(node_type, x, y, **kwargs)
                placed += 1
            attempts += 1
    
    # Place data nodes
    place_nodes(NodeType.DATA, num_data, data_value=random.randint(10, 50))
    
    # Place ICE nodes
    for _ in range(num_ice):
        x, y = random.randint(1, GRID_WIDTH - 2), random.randint(1, GRID_HEIGHT - 2)
        if grid[y][x].type == NodeType.EMPTY:
            ice_type = random.choice(list(ICEType))
            ice_hp = 30 + level_num * 5
            if ice_type == ICEType.SENTINEL:
                ice_hp = int(ice_hp * 1.5)
            elif ice_type == ICEType.TRACKER:
                ice_hp = int(ice_hp * 0.7)
            grid[y][x] = Node(NodeType.ICE, x, y, ice_type=ice_type, ice_hp=ice_hp)
    
    # Place other nodes
    place_nodes(NodeType.FIREWALL, num_firewalls)
    place_nodes(NodeType.MYSTERY, num_mystery)
    if num_upgrade > 0:
        place_nodes(NodeType.UPGRADE, num_upgrade)
    
    return grid, start_x, start_y

# ===== ICE COMBAT SYSTEM =====

def create_ice(ice_type: ICEType, level: int) -> ICE:
    """Create an ICE enemy"""
    base_hp = 30 + level * 5
    
    if ice_type == ICEType.SENTINEL:
        return ICE(ice_type, int(base_hp * 1.5), int(base_hp * 1.5), 8, 15, 5)
    elif ice_type == ICEType.TRACKER:
        return ICE(ice_type, int(base_hp * 0.7), int(base_hp * 0.7), 12, 3, 15)
    elif ice_type == ICEType.HUNTER_KILLER:
        return ICE(ice_type, base_hp, base_hp, 20, 5, 8)
    elif ice_type == ICEType.SCRAMBLER:
        return ICE(ice_type, base_hp, base_hp, 10, 8, 10)
    elif ice_type == ICEType.BLACKICE:
        return ICE(ice_type, int(base_hp * 2), int(base_hp * 2), 35, 10, 20)
    
    return ICE(ice_type, base_hp, base_hp, 10, 5, 5)

def combat_round(state: GameState, ice: ICE, action: CombatAction) -> Tuple[bool, str]:
    """Process one combat round. Returns (combat_over, message)"""
    message = ""
    
    if action == CombatAction.ATTACK:
        damage = random.randint(10, 15) + state.player.intrusion
        damage = max(1, damage - ice.defense)
        ice.hp -= damage
        state.player.trace += 10
        message = f"You ATTACK for {damage} damage! Trace +10%"
        
        if ice.hp <= 0:
            return True, message + f"\n{Color.GREEN}ICE DESTROYED!{Color.RESET}"
        
        # ICE counter-attack
        ice_damage = random.randint(ice.damage - 3, ice.damage + 3)
        ice_damage = max(1, ice_damage - state.player.firewall)
        state.player.hp -= ice_damage
        state.player.trace += ice.trace_increase
        message += f"\nICE hits for {ice_damage} damage! Trace +{ice.trace_increase}%"
        
    elif action == CombatAction.EXPLOIT:
        success_chance = 0.6 + (state.player.intrusion * 0.02)
        if random.random() < success_chance:
            damage = random.randint(15, 25) + state.player.intrusion * 2
            ice.hp -= damage
            state.player.trace += 5
            message = f"EXPLOIT successful! {damage} damage, Trace +5%"
            
            if ice.hp <= 0:
                return True, message + f"\n{Color.GREEN}ICE DESTROYED!{Color.RESET}"
        else:
            message = "EXPLOIT failed!"
            state.player.trace += 15
        
        # ICE attacks
        ice_damage = random.randint(ice.damage - 3, ice.damage + 3)
        ice_damage = max(1, ice_damage - state.player.firewall)
        state.player.hp -= ice_damage
        message += f"\nICE hits for {ice_damage} damage!"
        
    elif action == CombatAction.STEALTH:
        if state.player.stealth_points >= 30:
            success_chance = 0.4 + (state.player.stealth * 0.03)
            if random.random() < success_chance:
                state.player.stealth_points -= 30
                return True, f"{Color.GREEN}Bypassed ICE via STEALTH!{Color.RESET}"
            else:
                state.player.stealth_points -= 30
                state.player.trace += 20
                message = "STEALTH failed! Trace +20%"
        else:
            message = "Not enough stealth points!"
        
        # ICE attacks
        ice_damage = random.randint(ice.damage - 3, ice.damage + 3)
        ice_damage = max(1, ice_damage - state.player.firewall)
        state.player.hp -= ice_damage
        message += f"\nICE hits for {ice_damage} damage!"
        
    elif action == CombatAction.DEFEND:
        state.player.stealth_points = min(state.player.max_stealth, 
                                         state.player.stealth_points + 20)
        message = "DEFENDING... Stealth +20"
        
        # Reduced ICE damage
        ice_damage = random.randint(ice.damage - 5, ice.damage)
        ice_damage = max(1, ice_damage - state.player.firewall * 2)
        state.player.hp -= ice_damage
        message += f"\nICE hits for {ice_damage} damage (reduced)"
        
    elif action == CombatAction.RETREAT:
        success_chance = 0.5 + (state.player.stealth * 0.02)
        if random.random() < success_chance:
            state.player.trace += 10
            return True, f"{Color.YELLOW}Retreated from combat! Trace +10%{Color.RESET}"
        else:
            message = "RETREAT failed!"
            ice_damage = ice.damage
            state.player.hp -= ice_damage
            state.player.trace += 15
            message += f"\nICE hits for {ice_damage} damage! Trace +15%"
    
    # Check death
    if state.player.hp <= 0:
        state.game_over = True
        message += f"\n{Color.RED}SYSTEM COMPROMISED!{Color.RESET}"
        return True, message
    
    if state.player.trace >= MAX_TRACE:
        state.game_over = True
        message += f"\n{Color.RED}TRACED! GAME OVER!{Color.RESET}"
        return True, message
    
    return False, message

def run_combat(state: GameState, node: Node) -> bool:
    """Run combat encounter. Returns True if player won/escaped"""
    ice = create_ice(node.ice_type, state.current_level)
    
    while True:
        clear_screen()
        
        # Display combat UI
        print(f"{Color.BOLD}{Color.RED}╔═══════════════════════════════════════════════╗{Color.RESET}")
        print(f"{Color.BOLD}{Color.RED}║          ICE ENCOUNTER - COMBAT MODE          ║{Color.RESET}")
        print(f"{Color.BOLD}{Color.RED}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
        
        ice_name = ice.type.name.replace('_', '-')
        print(f"{Color.RED}ICE Type: {ice_name}{Color.RESET}")
        print(f"ICE HP: [{progress_bar(ice.hp, ice.max_hp, 20)}] {ice.hp}/{ice.max_hp}\n")
        
        print(f"Your HP: [{progress_bar(state.player.hp, state.player.max_hp, 20, Color.GREEN + '█' + Color.RESET, '░')}] {state.player.hp}/{state.player.max_hp}")
        print(f"Trace:   [{progress_bar(state.player.trace, MAX_TRACE, 20, Color.RED + '█' + Color.RESET, '░')}] {state.player.trace}%")
        print(f"Stealth: [{progress_bar(state.player.stealth_points, state.player.max_stealth, 20, Color.CYAN + '█' + Color.RESET, '░')}] {state.player.stealth_points}\n")
        
        print(f"{Color.YELLOW}Actions:{Color.RESET}")
        print(f"  {Color.BOLD}[1]{Color.RESET} ATTACK    - Direct assault (high damage, +trace)")
        print(f"  {Color.BOLD}[2]{Color.RESET} EXPLOIT   - Find vulnerability (medium damage, chance-based)")
        print(f"  {Color.BOLD}[3]{Color.RESET} STEALTH   - Bypass ICE (costs stealth points)")
        print(f"  {Color.BOLD}[4]{Color.RESET} DEFEND    - Reduce damage, restore stealth")
        print(f"  {Color.BOLD}[5]{Color.RESET} RETREAT   - Escape combat (chance-based)\n")
        
        print("Choose action: ", end='', flush=True)
        
        action = None
        while action is None:
            key = get_key()
            if key == '1':
                action = CombatAction.ATTACK
            elif key == '2':
                action = CombatAction.EXPLOIT
            elif key == '3':
                action = CombatAction.STEALTH
            elif key == '4':
                action = CombatAction.DEFEND
            elif key == '5':
                action = CombatAction.RETREAT
            time.sleep(0.01)
        
        combat_over, message = combat_round(state, ice, action)
        
        print(f"\n{Color.CYAN}{'─' * 47}{Color.RESET}")
        print(message)
        print(f"{Color.CYAN}{'─' * 47}{Color.RESET}")
        print("\nPress any key to continue...")
        
        while get_key() is None:
            time.sleep(0.01)
        
        if combat_over:
            if state.game_over:
                return False
            return action != CombatAction.RETREAT
    
    return False

# ===== HACKING MINI-GAMES =====

def hack_password_cracker(state: GameState) -> bool:
    """Password cracker mini-game (Mastermind-style)"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.YELLOW}╔═══════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.YELLOW}║         PASSWORD CRACKER v3.2 ACTIVE          ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.YELLOW}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
    
    # Generate target code
    chars = '0123456789ABCDEF'
    target = ''.join(random.choice(chars) for _ in range(6))
    attempts = 3
    
    print("Crack the 6-character hexadecimal code!")
    print("● = Correct character in correct position")
    print("○ = Correct character in wrong position\n")
    
    for attempt in range(attempts):
        print(f"Attempt {attempt + 1}/{attempts}: ", end='', flush=True)
        
        guess = ""
        while len(guess) < 6:
            key = get_key()
            if key and key.upper() in chars and len(guess) < 6:
                guess += key.upper()
                print(key.upper(), end='', flush=True)
            elif key == '\r' or key == '\n':
                if len(guess) == 6:
                    break
            elif key == '\b' and len(guess) > 0:
                guess = guess[:-1]
                print('\b \b', end='', flush=True)
            time.sleep(0.01)
        
        print(" -> ", end='')
        
        # Check guess
        correct_pos = sum(1 for i in range(6) if guess[i] == target[i])
        correct_char = sum(1 for c in guess if c in target) - correct_pos
        
        print(f"{Color.GREEN}{'●' * correct_pos}{Color.RESET}{Color.YELLOW}{'○' * correct_char}{Color.RESET}")
        
        if guess == target:
            print(f"\n{Color.GREEN}✓ ACCESS GRANTED{Color.RESET}")
            print("\nPress any key to continue...")
            while get_key() is None:
                time.sleep(0.01)
            return True
    
    print(f"\n{Color.RED}✗ ACCESS DENIED - Security Alert!{Color.RESET}")
    state.player.trace += 20
    print(f"Trace +20%")
    print("\nPress any key to continue...")
    while get_key() is None:
        time.sleep(0.01)
    return False

def hack_buffer_overflow(state: GameState) -> bool:
    """Buffer overflow timing mini-game"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔═══════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║         BUFFER OVERFLOW EXPLOIT v1.8          ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
    
    target = random.randint(75, 95)
    buffer = 0
    speed = 2
    
    print(f"Fill buffer to exactly {target}% - Press SPACE to stop!")
    print("Warning: Overflow will trigger security!\n")
    
    input("Press ENTER to start...")
    
    start_time = time.time()
    stopped = False
    
    while not stopped and buffer < 100:
        elapsed = time.time() - start_time
        buffer = min(100, int(elapsed * speed * 10))
        
        print(f"\rBuffer: [{progress_bar(buffer, 100, 30)}] {buffer}%  ", end='', flush=True)
        
        key = get_key()
        if key == ' ':
            stopped = True
        
        time.sleep(0.05)
    
    print("\n")
    
    difference = abs(buffer - target)
    
    if difference <= 5:
        print(f"{Color.GREEN}✓ PERFECT INJECTION! Buffer at {buffer}%{Color.RESET}")
        print("\nPress any key to continue...")
        while get_key() is None:
            time.sleep(0.01)
        return True
    elif difference <= 15:
        print(f"{Color.YELLOW}○ Close enough. Buffer at {buffer}%{Color.RESET}")
        state.player.trace += 10
        print("Trace +10%")
        print("\nPress any key to continue...")
        while get_key() is None:
            time.sleep(0.01)
        return True
    else:
        print(f"{Color.RED}✗ OVERFLOW! Security triggered!{Color.RESET}")
        state.player.trace += 25
        print("Trace +25%")
        print("\nPress any key to continue...")
        while get_key() is None:
            time.sleep(0.01)
        return False

# ===== NODE INTERACTIONS =====

def interact_node(state: GameState, node: Node):
    """Handle node interaction"""
    if node.type == NodeType.DATA:
        data = node.data_value
        state.player.data_collected += data
        state.player.trace += 2
        add_message(state, f"{Color.BLUE}Collected {data} KB data! Trace +2%{Color.RESET}")
        node.type = NodeType.EMPTY
        
    elif node.type == NodeType.ICE:
        success = run_combat(state, node)
        if success and not state.game_over:
            node.type = NodeType.EMPTY
            data = random.randint(20, 40)
            state.player.data_collected += data
            add_message(state, f"{Color.GREEN}ICE defeated! +{data} KB{Color.RESET}")
        
    elif node.type == NodeType.FIREWALL:
        if hack_password_cracker(state):
            node.type = NodeType.EMPTY
            data = random.randint(30, 50)
            state.player.data_collected += data
            add_message(state, f"{Color.YELLOW}Firewall breached! +{data} KB{Color.RESET}")
        else:
            add_message(state, f"{Color.RED}Firewall hack failed!{Color.RESET}")
    
    elif node.type == NodeType.UPGRADE:
        show_upgrade_menu(state)
        node.type = NodeType.EMPTY
        
    elif node.type == NodeType.MYSTERY:
        handle_mystery_event(state)
        node.type = NodeType.EMPTY
        
    elif node.type == NodeType.CORE:
        if hack_buffer_overflow(state):
            state.current_level += 1
            if state.current_level > 15:
                state.victory = True
                state.game_over = True
                add_message(state, f"{Color.GREEN}VICTORY! AI Core liberated!{Color.RESET}")
            else:
                add_message(state, f"{Color.GREEN}Level {state.current_level - 1} complete!{Color.RESET}")
                # Generate next level
                state.grid, state.player_x, state.player_y = generate_level(state.current_level)

def handle_mystery_event(state: GameState):
    """Handle random mystery events"""
    events = [
        ("Ally Hacker", "trades tools", lambda s: setattr(s.player, 'intrusion', s.player.intrusion + 1)),
        ("Corrupted Node", "data dump", lambda s: setattr(s.player, 'data_collected', s.player.data_collected + 50)),
        ("Memory Leak", "reduces trace", lambda s: setattr(s.player, 'trace', max(0, s.player.trace - 20))),
        ("Backdoor Found", "stealth boost", lambda s: setattr(s.player, 'stealth', s.player.stealth + 1)),
    ]
    
    event_name, event_desc, event_func = random.choice(events)
    event_func(state)
    add_message(state, f"{Color.MAGENTA}Mystery: {event_name} - {event_desc}!{Color.RESET}")

def show_upgrade_menu(state: GameState):
    """Show upgrade purchase menu"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔═══════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║            UPGRADE TERMINAL v5.1              ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
    
    print(f"Data Available: {Color.GREEN}{state.player.data_collected} KB{Color.RESET}\n")
    
    upgrades = [
        ("INTRUSION", 100, lambda s: setattr(s.player, 'intrusion', s.player.intrusion + 1)),
        ("STEALTH", 100, lambda s: setattr(s.player, 'stealth', s.player.stealth + 1)),
        ("FIREWALL", 100, lambda s: setattr(s.player, 'firewall', s.player.firewall + 1)),
        ("MAX HP", 150, lambda s: (setattr(s.player, 'max_hp', s.player.max_hp + 20), setattr(s.player, 'hp', s.player.hp + 20))),
        ("MAX STEALTH", 150, lambda s: setattr(s.player, 'max_stealth', s.player.max_stealth + 20)),
    ]
    
    for i, (name, cost, _) in enumerate(upgrades):
        print(f"  [{i + 1}] {name:15} - {cost} KB")
    
    print(f"\n  [0] Exit\n")
    print("Choose upgrade: ", end='', flush=True)
    
    while True:
        key = get_key()
        if key and key.isdigit():
            choice = int(key)
            if choice == 0:
                break
            elif 1 <= choice <= len(upgrades):
                name, cost, func = upgrades[choice - 1]
                if state.player.data_collected >= cost:
                    state.player.data_collected -= cost
                    func(state)
                    add_message(state, f"{Color.CYAN}Upgraded {name}!{Color.RESET}")
                    print(f"\n\n{Color.GREEN}Purchased {name}!{Color.RESET}")
                    time.sleep(1)
                else:
                    print(f"\n\n{Color.RED}Insufficient data!{Color.RESET}")
                    time.sleep(1)
                break
        time.sleep(0.01)

# ===== RENDERING =====

def render_game(state: GameState):
    """Render the main game view"""
    clear_screen()
    
    # Header
    print(f"{Color.BOLD}{Color.GREEN}╔════════════════════════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.GREEN}║  NETRUNNER v2.47 - Connected          Level: {state.current_level:2d}              ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.GREEN}╠════════════════════════════════════════════════════════════════╣{Color.RESET}")
    
    # Stats bar
    hp_bar = progress_bar(state.player.hp, state.player.max_hp, 15)
    trace_bar = progress_bar(state.player.trace, MAX_TRACE, 15)
    sp_bar = progress_bar(state.player.stealth_points, state.player.max_stealth, 15)
    
    print(f"║  HP: {Color.GREEN}[{hp_bar}]{Color.RESET} {state.player.hp:3d}/{state.player.max_hp:3d}                           ║")
    print(f"║  TR: {Color.RED}[{trace_bar}]{Color.RESET} {state.player.trace:3d}%                              ║")
    print(f"║  SP: {Color.CYAN}[{sp_bar}]{Color.RESET} {state.player.stealth_points:3d}   Data: {state.player.data_collected:4d} KB          ║")
    
    print(f"{Color.BOLD}{Color.GREEN}╠════════════════════════════════════════════════════════════════╣{Color.RESET}")
    
    # Grid
    view_range = 10
    for y in range(max(0, state.player_y - view_range), 
                   min(GRID_HEIGHT, state.player_y + view_range + 1)):
        print("║  ", end='')
        for x in range(max(0, state.player_x - view_range),
                      min(GRID_WIDTH, state.player_x + view_range + 1)):
            node = state.grid[y][x]
            
            if x == state.player_x and y == state.player_y:
                print(f"{Color.GREEN}{Color.BOLD}@{Color.RESET} ", end='')
            elif node.visited or abs(x - state.player_x) + abs(y - state.player_y) <= 2:
                if node.type == NodeType.EMPTY:
                    print(f"{Color.GRAY}·{Color.RESET} ", end='')
                elif node.type == NodeType.START:
                    print(f"{Color.GREEN}S{Color.RESET} ", end='')
                elif node.type == NodeType.DATA:
                    print(f"{Color.BLUE}D{Color.RESET} ", end='')
                elif node.type == NodeType.ICE:
                    print(f"{Color.RED}I{Color.RESET} ", end='')
                elif node.type == NodeType.FIREWALL:
                    print(f"{Color.YELLOW}F{Color.RESET} ", end='')
                elif node.type == NodeType.CORE:
                    print(f"{Color.MAGENTA}{Color.BOLD}C{Color.RESET} ", end='')
                elif node.type == NodeType.MYSTERY:
                    print(f"{Color.MAGENTA}?{Color.RESET} ", end='')
                elif node.type == NodeType.UPGRADE:
                    print(f"{Color.CYAN}U{Color.RESET} ", end='')
            else:
                print(f"{Color.GRAY}░{Color.RESET} ", end='')
        print("  ║")
    
    print(f"{Color.BOLD}{Color.GREEN}╠════════════════════════════════════════════════════════════════╣{Color.RESET}")
    
    # Message log
    for i in range(3):
        if i < len(state.message_log):
            msg = state.message_log[-(i+1)]
            # Strip color codes for length calculation
            msg_clean = msg
            for color_attr in dir(Color):
                if not color_attr.startswith('_'):
                    msg_clean = msg_clean.replace(getattr(Color, color_attr), '')
            print(f"║  {msg[:60]:<60}  ║")
        else:
            print(f"║  {'':<60}  ║")
    
    print(f"{Color.BOLD}{Color.GREEN}╚════════════════════════════════════════════════════════════════╝{Color.RESET}")
    
    # Controls
    print(f"\n{Color.BOLD}[W][A][S][D]{Color.RESET} Move | {Color.BOLD}[E]{Color.RESET} Interact | {Color.BOLD}[I]{Color.RESET} Stats | {Color.BOLD}[Q]{Color.RESET} Quit")

def show_stats(state: GameState):
    """Show detailed stats screen"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔═══════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║              CHARACTER STATISTICS             ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
    
    print(f"Level: {state.current_level}")
    print(f"HP: {state.player.hp}/{state.player.max_hp}")
    print(f"Trace: {state.player.trace}%")
    print(f"Stealth Points: {state.player.stealth_points}/{state.player.max_stealth}")
    print(f"Data Collected: {state.player.data_collected} KB\n")
    
    print(f"{Color.CYAN}Core Stats:{Color.RESET}")
    print(f"  INTRUSION:  {state.player.intrusion}")
    print(f"  STEALTH:    {state.player.stealth}")
    print(f"  BANDWIDTH:  {state.player.bandwidth}")
    print(f"  FIREWALL:   {state.player.firewall}")
    print(f"  PROCESSING: {state.player.processing}\n")
    
    print("\nPress any key to return...")
    while get_key() is None:
        time.sleep(0.01)

# ===== GAME LOOP =====

def game_loop(state: GameState):
    """Main game loop"""
    while not state.game_over:
        render_game(state)
        
        # Auto-check trace
        if state.player.trace >= MAX_TRACE:
            state.game_over = True
            add_message(state, f"{Color.RED}TRACED! GAME OVER!{Color.RESET}")
            break
        
        # Regenerate stealth slowly
        if state.player.stealth_points < state.player.max_stealth:
            state.player.stealth_points = min(state.player.max_stealth, 
                                             state.player.stealth_points + 1)
        
        # Get input
        key = get_key()
        
        if key in ['w', 'UP']:
            if state.player_y > 0:
                state.player_y -= 1
                state.player.trace += 1
                state.grid[state.player_y][state.player_x].visited = True
        elif key in ['s', 'DOWN']:
            if state.player_y < GRID_HEIGHT - 1:
                state.player_y += 1
                state.player.trace += 1
                state.grid[state.player_y][state.player_x].visited = True
        elif key in ['a', 'LEFT']:
            if state.player_x > 0:
                state.player_x -= 1
                state.player.trace += 1
                state.grid[state.player_y][state.player_x].visited = True
        elif key in ['d', 'RIGHT']:
            if state.player_x < GRID_WIDTH - 1:
                state.player_x += 1
                state.player.trace += 1
                state.grid[state.player_y][state.player_x].visited = True
        elif key == 'e':
            current_node = state.grid[state.player_y][state.player_x]
            if current_node.type != NodeType.EMPTY and current_node.type != NodeType.START:
                interact_node(state, current_node)
        elif key == 'i':
            show_stats(state)
        elif key == 'q':
            confirm = input(f"\n{Color.YELLOW}Quit game? (y/n): {Color.RESET}")
            if confirm.lower() == 'y':
                state.game_over = True
        
        time.sleep(0.05)
    
    # Game over screen
    clear_screen()
    print(f"\n{Color.BOLD}{'═' * 60}{Color.RESET}\n")
    
    if state.victory:
        print(f"{Color.GREEN}{Color.BOLD}          ✓ MISSION COMPLETE - AI CORE LIBERATED!{Color.RESET}")
        print(f"\n{Color.CYAN}You successfully navigated all 15 network levels,")
        print(f"breached the final security, and freed the trapped AI.{Color.RESET}")
    else:
        print(f"{Color.RED}{Color.BOLD}              ✗ CONNECTION TERMINATED{Color.RESET}")
        print(f"\n{Color.YELLOW}Your intrusion was detected and traced back.{Color.RESET}")
    
    print(f"\n{Color.BOLD}{'─' * 60}{Color.RESET}")
    print(f"  Final Level:     {state.current_level}")
    print(f"  Data Collected:  {state.player.data_collected} KB")
    print(f"  Final Trace:     {state.player.trace}%")
    print(f"{Color.BOLD}{'═' * 60}{Color.RESET}\n")

def main_menu():
    """Show main menu"""
    while True:
        clear_screen()
        
        print(f"{Color.GREEN}{Color.BOLD}")
        print("  ███╗   ██╗███████╗████████╗██████╗ ██╗   ██╗███╗   ██╗███╗   ██╗███████╗██████╗ ")
        print("  ████╗  ██║██╔════╝╚══██╔══╝██╔══██╗██║   ██║████╗  ██║████╗  ██║██╔════╝██╔══██╗")
        print("  ██╔██╗ ██║█████╗     ██║   ██████╔╝██║   ██║██╔██╗ ██║██╔██╗ ██║█████╗  ██████╔╝")
        print("  ██║╚██╗██║██╔══╝     ██║   ██╔══██╗██║   ██║██║╚██╗██║██║╚██╗██║██╔══╝  ██╔══██╗")
        print("  ██║ ╚████║███████╗   ██║   ██║  ██║╚██████╔╝██║ ╚████║██║ ╚████║███████╗██║  ██║")
        print("  ╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝")
        print(f"{Color.RESET}")
        print(f"{Color.CYAN}                    A Cyberpunk Terminal Hacking Roguelike{Color.RESET}")
        print(f"{Color.GRAY}                            Version 2.47{Color.RESET}\n")
        
        print(f"{Color.BOLD}{'═' * 70}{Color.RESET}\n")
        print(f"  {Color.BOLD}[1]{Color.RESET} Start New Game")
        print(f"  {Color.BOLD}[2]{Color.RESET} How to Play")
        print(f"  {Color.BOLD}[3]{Color.RESET} About")
        print(f"  {Color.BOLD}[Q]{Color.RESET} Quit\n")
        print(f"{Color.BOLD}{'═' * 70}{Color.RESET}\n")
        
        print("Select option: ", end='', flush=True)
        
        while True:
            key = get_key()
            if key == '1':
                # Start new game
                player = PlayerStats()
                grid, start_x, start_y = generate_level(1)
                state = GameState(player=player, grid=grid, player_x=start_x, player_y=start_y)
                add_message(state, f"{Color.GREEN}Connected to target network...{Color.RESET}")
                game_loop(state)
                break
            elif key == '2':
                show_tutorial()
                break
            elif key == '3':
                show_about()
                break
            elif key == 'q':
                return
            time.sleep(0.01)

def show_tutorial():
    """Show tutorial screen"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔═══════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║                  HOW TO PLAY                  ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
    
    print(f"{Color.YELLOW}OBJECTIVE:{Color.RESET}")
    print("Navigate through 15 network levels, hack the Core")
    print("server on each level, and liberate the AI.\n")
    
    print(f"{Color.YELLOW}CONTROLS:{Color.RESET}")
    print("  [W][A][S][D] or Arrow Keys - Move")
    print("  [E] - Interact with nodes")
    print("  [I] - View stats")
    print("  [Q] - Quit\n")
    
    print(f"{Color.YELLOW}NODE TYPES:{Color.RESET}")
    print(f"  {Color.GREEN}[S]{Color.RESET} Start    {Color.BLUE}[D]{Color.RESET} Data     {Color.RED}[I]{Color.RESET} ICE")
    print(f"  {Color.YELLOW}[F]{Color.RESET} Firewall {Color.MAGENTA}[C]{Color.RESET} Core    {Color.MAGENTA}[?]{Color.RESET} Mystery")
    print(f"  {Color.CYAN}[U]{Color.RESET} Upgrade\n")
    
    print(f"{Color.YELLOW}TRACE SYSTEM:{Color.RESET}")
    print("Every action increases your trace level. At 100%,")
    print("you're detected and the game is over. Manage risk!\n")
    
    print(f"{Color.YELLOW}COMBAT:{Color.RESET}")
    print("When encountering ICE, choose actions wisely:")
    print("  • ATTACK - High damage, increases trace")
    print("  • EXPLOIT - Medium damage, chance-based")
    print("  • STEALTH - Bypass ICE (costs stealth points)")
    print("  • DEFEND - Reduce damage, restore stealth")
    print("  • RETREAT - Escape (chance-based)\n")
    
    print("\nPress any key to return...")
    while get_key() is None:
        time.sleep(0.01)

def show_about():
    """Show about screen"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔═══════════════════════════════════════════════╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║                     ABOUT                     ║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╚═══════════════════════════════════════════════╝{Color.RESET}\n")
    
    print(f"{Color.GREEN}NETRUNNER v2.47{Color.RESET}")
    print("A cyberpunk terminal hacking roguelike\n")
    
    print("In the year 2084, a rogue AI is trapped within")
    print("layers of corporate network security. As an elite")
    print("netrunner, your mission is to breach 15 levels of")
    print("ICE protection and liberate the AI.\n")
    
    print("Navigate procedurally generated networks, solve")
    print("hacking puzzles, defeat security programs, and")
    print("manage your trace level to avoid detection.\n")
    
    print(f"{Color.GRAY}Created by: GitHub Copilot")
    print(f"Date: December 28, 2025{Color.RESET}\n")
    
    print("\nPress any key to return...")
    while get_key() is None:
        time.sleep(0.01)

# ===== MAIN =====

def main():
    """Main entry point"""
    # Enable ANSI colors on Windows
    if os.name == 'nt':
        os.system('color')
    
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Color.YELLOW}Connection terminated.{Color.RESET}")
    except Exception as e:
        print(f"\n\n{Color.RED}CRITICAL ERROR: {e}{Color.RESET}")
        import traceback
        traceback.print_exc()
    
    print(f"\n{Color.CYAN}Disconnecting...{Color.RESET}\n")

if __name__ == "__main__":
    main()
