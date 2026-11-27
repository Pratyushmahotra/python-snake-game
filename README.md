Python Snake Game

A classic arcade Snake game engineered entirely from scratch using Python and its built-in turtle module. Built independently without external game engines or third-party frameworks, this project demonstrates a strong command of core programming fundamentals—implementing continuous movement, coordinate-based collision detection, and dynamic segment tracking from the ground up.

Features

Grid & Directional Movement: Smooth, continuous movement controlled via keyboard inputs (W, A, S, D or Arrow keys) with directional locking to prevent instant 180-degree self-collisions.

Randomized Food Spawning: Dynamically generates food at random (x, y) coordinates within the screen boundaries each time the snake consumes a target.

Dynamic Tail Growth: Appends new body segments to the snake upon scoring and updates each segment's position sequentially to follow the head.

Collision Detection: Tracks real-time coordinates to detect boundary (wall) impacts and self-collisions with the snake's own tail, cleanly resetting the game state upon impact.

Tech Stack

Language: Python 3

Graphics & Rendering: Turtle Graphics (Python Standard Library)

Core Utilities: Random & Time Modules (Python Standard Library)

Getting Started

Clone the repository:

Bash
git clone https://github.com/yourusername/python-snake-game.git
Navigate to the project directory:

Bash
cd python-snake-game
Run the application:

Bash
python main.py
(Replace main.py with the actual filename if it differs in your repository.)

Controls

Action	Key Binding
Move Up	W / Up Arrow
Move Down	S / Down Arrow
Move Left	A / Left Arrow
Move Right	D / Right Arrow
Engineering Highlights & Concepts Applied

From-Scratch Architecture: Designed and wrote the complete game loop, state management, and rendering logic manually without relying on pre-built physics or game libraries.

Event-Driven Programming: Implemented responsive keyboard listeners to capture and validate real-time user input.

Frame & Timing Control: Managed screen refresh rates and loop delays to ensure consistent gameplay speed.

Data Structure Manipulation: Utilized lists to store, shift, and dynamically expand tail segment coordinates frame by frame.

Coordinate Geometry: Applied distance and boundary calculations to handle precise collision logic.
