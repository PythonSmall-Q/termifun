# Quick Start Guide - TermiFun Collection

Welcome to TermiFun! This guide will get you playing in under a minute.

## 🚀 Installation

1. **Navigate to the folder:**
   ```bash
   cd c:\Users\seans\Documents\GitHub\termifun
   ```

2. **Run the launcher:**
   ```bash
   python launcher.py
   ```

That's it! No installation, no dependencies!

## 🎮 Using the Launcher

### Main Menu
When you start, you'll see:
```
  ████████╗███████╗██████╗ ███╗   ███╗██╗███████╗██╗   ██╗███╗   ██╗
     Terminal Games Collection v1.0
         Choose Your Adventure
```

### Navigation
- **↑/↓ Arrow Keys** - Browse games
- **Number Keys (1-5)** - Quick select
- **Enter** - Launch selected game
- **Q** - Quit launcher

### Game Info
Each game card shows:
- 🎯 **Name** - Game title
- 📝 **Description** - What the game is about
- ⚡ **Difficulty** - Easy, Medium, or Hard
- ⏱️ **Playtime** - Estimated time per session

## 🎯 The Games

### 1. NETRUNNER 🟢
**Hacking Roguelike** | Hard | 20-30 min
- Breach networks and defeat ICE
- Turn-based combat
- Hacking mini-games
- 15 challenging levels

**Quick Tips:**
- Watch your trace level (red bar)
- Use EXPLOIT for safer combat
- Collect data for upgrades

### 2. CYBER SNAKE 🔵
**Classic Arcade** | Easy | 5-10 min
- Eat food to grow
- Avoid walls and yourself
- Beat your high score

**Quick Tips:**
- Plan ahead
- Use edges strategically
- Speed increases as you grow

### 3. BLOCK DROP 🟣
**Tetris Puzzle** | Medium | 10-20 min
- Stack falling blocks
- Clear lines for points
- Survive as long as possible

**Quick Tips:**
- Keep the stack low
- Rotate with UP arrow
- Complete lines for combos

### 4. DUNGEON QUEST 🟡
**Dungeon Crawler** | Medium | 15-25 min
- Explore random dungeons
- Fight enemies
- Collect treasure
- Reach floor 10

**Quick Tips:**
- Explore for treasure
- Use potions wisely
- Enemy AI is predictable

### 5. MEMORY MATCH 🔵
**Memory Puzzle** | Easy | 5-10 min
- Match pairs of cards
- Remember positions
- Minimize moves

**Quick Tips:**
- Create a mental map
- Focus on one area first
- Under 12 moves = Perfect!

## 🎮 Universal Controls

Most games share these controls:
- **W/A/S/D** or **Arrow Keys** - Move/Navigate
- **Space** or **Enter** - Select/Action
- **Q** - Quit to launcher

Each game also has specific controls shown on-screen.

## 💡 First Time Playing?

### Try This Order:
1. **MEMORY MATCH** - Easy warm-up (5 min)
2. **CYBER SNAKE** - Classic fun (10 min)
3. **BLOCK DROP** - Puzzle challenge (15 min)
4. **DUNGEON QUEST** - Adventure time (20 min)
5. **NETRUNNER** - Epic challenge (30 min)

## ⚡ Quick Commands

### Launch Launcher
```bash
python launcher.py
```

### Run Game Directly
```bash
python games/netrunner.py
python games/snake.py
python games/blockdrop.py
python games/dungeon.py
python games/memory.py
```

## 🆘 Troubleshooting

### Colors Not Showing (Windows)
- Use Windows Terminal or Windows 10+ Command Prompt
- Run: `python launcher.py`

### Game Won't Start
- Make sure you're in the termifun directory
- Check that the `games/` folder exists
- Verify Python 3.7+ is installed: `python --version`

### Keyboard Not Working
- Make sure terminal window is focused
- Try running as administrator (Windows)
- Check that msvcrt is available (Windows)

## 🎯 Achievement Ideas

Try these challenges:

### NETRUNNER
- ⭐ Complete level 1
- ⭐⭐ Reach level 5
- ⭐⭐⭐ Beat all 15 levels
- 🏆 Win with trace under 50%

### CYBER SNAKE
- ⭐ Score 50 points
- ⭐⭐ Score 100 points
- ⭐⭐⭐ Score 200+ points
- 🏆 Fill half the screen

### BLOCK DROP
- ⭐ Clear 10 lines
- ⭐⭐ Clear 50 lines
- ⭐⭐⭐ Reach level 5
- 🏆 Clear 4 lines at once

### DUNGEON QUEST
- ⭐ Reach floor 3
- ⭐⭐ Collect 500 gold
- ⭐⭐⭐ Beat floor 10
- 🏆 Win without using potions

### MEMORY MATCH
- ⭐ Complete puzzle
- ⭐⭐ Complete under 20 moves
- ⭐⭐⭐ Complete under 15 moves
- 🏆 Perfect score (12 moves)

## 📚 More Information

- **Full Documentation**: See README.md
- **Game Design**: See GAME_DESIGN.md (NETRUNNER)
- **Requirements**: See requirements.txt

## 🎮 Ready to Play!

Start the launcher now:
```bash
python launcher.py
```

Choose your game and have fun!

---

**Need help?** Press Q in any game to return to the launcher and try something else!

**Enjoy your terminal gaming adventure! 🚀**
