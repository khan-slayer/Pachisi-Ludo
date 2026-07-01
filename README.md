# Pachisi (Ludo) Game

A digital implementation of the classic board game Pachisi (Ludo) built using Python and the Tkinter GUI library.

## Features
- **4 Player Support:** Play locally with up to 4 players (Red, Blue, Green, Yellow).
- **Custom Player Names:** Personalize the game by entering your own names in the startup launcher.
- **Interactive UI:** A colorful and interactive board built purely with Tkinter Canvas.
- **Automated Mechanics:** The game handles turns, dice rolls, eliminating opponent pieces, and moving pieces automatically according to the dice roll.

## Requirements
- Python 3.x
- `Pillow` library (for image processing)

## Installation & Setup
1. Clone the repository to your local machine.
2. Install the required dependencies using pip:
   ```bash
   pip install Pillow
   ```
3. Run the main game file:
   ```bash
   python main.py
   ```

## How to Play
1. Launch the game and enter the player names in the setup window.
2. Click **Start Game**.
3. Players take turns rolling the dice by clicking the "Roll!" button on the right.
4. If you roll a 6, you can bring a piece out of your base.
5. Click on the piece you want to move. The game will automatically calculate its path.
6. The first player to get all their pieces to the center wins!

## Credits
A project by Abdullah, Mahad & Rashad.
