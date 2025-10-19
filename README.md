# Christmas Tree Animation

A Python program that displays a beautiful Christmas tree with blinking colors and Justin Bieber's "Mistletoe" lyrics.

## Features

- 🎄 Animated Christmas tree with blinking colors
- 🎵 Justin Bieber's "Mistletoe" lyrics display
- 🌈 Random color changes for each tree element
- 🎅 Christmas-themed interface

## Installation

1. Make sure you have Python 3.6+ installed
2. (Optional) For music playback, install pygame:
   ```bash
   pip install pygame
   ```
   Note: The program works without pygame, just without music playback.

## Usage

1. (Optional) Place your song MP3 file in the same folder and name it `song.mp3`
2. Run the program:
   ```bash
   python christmas_tree.py
   ```

The program will display:
- A Christmas tree with blinking colored lights
- Song lyrics with typing effect
- Background music (if MP3 file is provided and pygame is installed)
- Continuous animation until you press Ctrl+C to exit

## Requirements

- Python 3.6+
- No external dependencies required!

## How it works

The program uses:
- ASCII art to create the Christmas tree shape
- Random color selection for each asterisk (*) in the tree
- Time delays to create the blinking effect
- ANSI color codes for cross-platform colored output

Enjoy the Christmas spirit! 🎄✨
