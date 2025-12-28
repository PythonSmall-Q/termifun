# TermiFun

> A collection of fun terminal-based games

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/license-MIT-green)
![Games](https://img.shields.io/badge/games-5-brightgreen)

## 🎮 About

**TermiFun** is a curated collection of five exciting terminal-based games, each offering unique gameplay experiences. All games are completely local, require no internet connection, and use only Python's standard library.

From cyberpunk hacking adventures to classic arcade action, puzzle challenges to dungeon crawling - there's something for every terminal gaming enthusiast!

## ✨ Featured Games

### 1. 🟢 NETRUNNER
**Cyberpunk Hacking Roguelike** | Difficulty: Hard | 20-30 min

Breach procedurally generated network systems, defeat ICE programs, and liberate a trapped AI across 15 challenging levels.
- Procedural level generation
- Turn-based ICE combat with 5 action types
- Hacking mini-games (Password Cracker, Buffer Overflow)
- Trace pressure system
- RPG-style upgrades

### 2. 🔵 CYBER SNAKE
**Classic Arcade Action** | Difficulty: Easy | 5-10 min

The timeless snake game with a cyberpunk twist. Eat food to grow longer without hitting walls or yourself.
- Smooth controls and animations
- Increasing difficulty
- Score tracking
- Colorful ASCII graphics

### 3. 🟣 BLOCK DROP
**Tetris-Style Puzzle** | Difficulty: Medium | 10-20 min

Stack falling blocks and clear lines in this addictive puzzle game.
- 7 classic tetromino shapes
- Line clearing mechanics
- Progressive difficulty
- Level and score system

### 4. 🟡 DUNGEON QUEST
**Roguelike Dungeon Crawler** | Difficulty: Medium | 15-25 min

Explore procedurally generated dungeons, fight enemies, collect treasure, and survive 10 floors.
- Random dungeon generation
- Turn-based combat
- Enemy AI
- Gold and potion collection
- Progressive difficulty

### 5. 🔵 MEMORY MATCH
**Memory Puzzle Game** | Difficulty: Easy | 5-10 min

Test your memory by matching pairs of cards in this classic puzzle game.
- 4x4 grid with 8 pairs
- Move counting
- Performance ratings
- Colorful symbols

## 🎯 Common Features

### Universal Controls
Most games use intuitive keyboard controls:
- **Arrow Keys** or **[W][A][S][D]** - Movement
- **[Space]** or **[Enter]** - Select/Action
- **[Q]** - Quit to menu

### Shared Features
- ✅ **Fully Local** - No internet required
- ✅ **No Dependencies** - Pure Python standard library
- ✅ **Cross-Platform** - Windows, Linux, macOS
- ✅ **Colorful ASCII** - Rich terminal graphics
- ✅ **Score Tracking** - Track your performance
- ✅ **Instant Play** - No installation needed

## 🚀 Installation

### Requirements
- Python 3.7 or higher
- Windows, Linux, or macOS
- Terminal with ANSI color support

### Quick Start

1. Clone the repository:
```bash
git clone https://github.com/yourusername/termifun.git
cd termifun
```

2. Run the launcher:
```bash
python launcher.py
```

3. Choose your game and press Enter!

That's it! No external dependencies required - uses only Python standard library.

### Running Individual Games

You can also run games directly:
```bash
python games/netrunner.py
python games/snake.py
python games/blockdrop.py
python games/dungeon.py
python games/memory.py
```

## 📖 How to Play

1. **Launch TermiFun** - Run `python launcher.py`
2. **Browse Games** - Use arrow keys or number keys (1-5) to select
3. **Read Description** - Each game shows difficulty and playtime
4. **Press Enter** - Launch the selected game
5. **Play and Enjoy** - Each game has its own controls and objectives
6. **Return to Menu** - Press Q in any game to quit back to launcher
7. **Try Them All** - Explore all 5 unique gaming experiences!

## 🎨 Screenshots

### Launcher Menu
```
  ████████╗███████╗██████╗ ███╗   ███╗██╗███████╗██╗   ██╗███╗   ██╗
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║██╔════╝██║   ██║████╗  ██║
     ██║   █████╗  ██████╔╝██╔████╔██║██║█████╗  ██║   ██║██╔██╗ ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██╔══╝  ██║   ██║██║╚██╗██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║     ╚██████╔╝██║ ╚████║
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═══╝

              Terminal Games Collection v1.0
                  Choose Your Adventure

═══════════════════════════════════════════════════════════════════════
```

### Game Selection
Browse through five unique games, each with:
- Colorful themed borders
- Difficulty rating
- Estimated playtime
- Clear descriptions

## 🔧 Technical Details

- **Language**: Python 3.7+
- **Dependencies**: None (standard library only)
- **Platform**: Cross-platform (Windows, Linux, macOS)
- **Graphics**: ANSI color terminal output
- **Input**: Keyboard (msvcrt on Windows, adaptable for Unix)
- **Architecture**: Modular game structure with central launcher

## 📁 Project Structure

```
termifun/
├── launcher.py          # Main game launcher
├── games/
│   ├── netrunner.py     # Hacking roguelike
│   ├── snake.py         # Classic snake game
│   ├── blockdrop.py     # Tetris-style puzzle
│   ├── dungeon.py       # Dungeon crawler
│   └── memory.py        # Memory matching game
├── README.md            # This file
├── QUICKSTART.md        # Quick start guide
├── GAME_DESIGN.md       # Original design document
└── requirements.txt     # Requirements info (no packages needed!)
```

## 🏆 Tips & Strategy

### NETRUNNER
- Manage your trace level carefully
- Use EXPLOIT for safer combat
- Upgrade INTRUSION early
- Save stealth points for emergencies

### CYBER SNAKE
- Plan your path ahead
- Use the edges strategically
- Don't trap yourself in corners

### BLOCK DROP
- Keep the stack low
- Save space for I-pieces
- Clear multiple lines for bonus points

### DUNGEON QUEST
- Explore thoroughly for treasure
- Heal before difficult fights
- Enemy AI is predictable - use it!

### MEMORY MATCH
- Create a mental map
- Remember card positions
- Minimize moves for better ratings

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest new games
- Improve existing games
- Submit pull requests
- Share your high scores

## 📜 License

MIT License - feel free to modify and distribute!

## 🎮 Future Enhancements

Planned features:
- [ ] Save/load system for all games
- [ ] Global leaderboards
- [ ] Achievement system
- [ ] More games (suggestions welcome!)
- [ ] Unix keyboard input support
- [ ] Colorblind mode
- [ ] Replay system

## 👨‍💻 Author

Created with passion for terminal gaming on December 28, 2025

## 🎉 Acknowledgments

Inspired by classic terminal games and roguelikes:
- Brogue (roguelike mechanics)
- Hacknet (hacking theme)
- Cogmind (ASCII aesthetics)
- Classic arcade games

---

**Ready to play?**

Run `python launcher.py` and choose your adventure!

```
  ████████╗███████╗██████╗ ███╗   ███╗██╗███████╗██╗   ██╗███╗   ██╗
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║██╔════╝██║   ██║████╗  ██║
     ██║   █████╗  ██████╔╝██╔████╔██║██║█████╗  ██║   ██║██╔██╗ ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██╔══╝  ██║   ██║██║╚██╗██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║     ╚██████╔╝██║ ╚████║
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═══╝
```
