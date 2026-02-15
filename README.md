# Piano Glove Project 🎹🧤

A collaborative project that turns a glove into a musical instrument using Arduino and Python.

## 📝 Description

The **Piano Glove** is an interactive wearable device that allows users to play musical notes by tapping their fingers. It uses an Arduino to detect finger presses and sends signals to a Python script, which plays the corresponding piano notes.

## 🚀 Getting Started

### Prerequisites

*   **Hardware**:
    *   Arduino board (e.g., Uno, Nano)
    *   Glove with conductive contact points (or buttons)
    *   Resistors and connecting wires
*   **Software**:
    *   Python 3.x
    *   Arduino IDE

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/YOUR_USERNAME/piano-glove.git
    cd piano-glove
    ```

2.  **Install Python dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Upload Arduino Code**:
    *   Open `firmware/piano_glove.ino` in Arduino IDE.
    *   Select your board and COM port.
    *   Upload the sketch.

4.  **Setup the Sounds**:
    *   Navigate to the `src` directory.
    *   Run the setup script to generate placeholder sounds (or add your own):
        ```bash
        python setup_sounds.py
        ```
    *   *Note: Replace the generated placeholder mp3 files in `assets/sounds/` with real piano note recordings for the best experience.*

### Usage

1.  Connect your Arduino to the computer via USB.
2.  Run the Python script:
    ```bash
    python src/main.py
    ```
3.  Enter the COM port when prompted (e.g., `COM3` on Windows).
4.  Tap your fingers to play music! produced by the glove.

## 📂 Project Structure

```
piano-glove/
├── assets/          # Media assets
│   └── sounds/      # MP3 files for piano notes
├── firmware/        # Arduino sketches
│   └── piano_glove.ino
├── src/             # Python source code
│   ├── main.py      # Main application script
│   └── setup_sounds.py
├── requirements.txt # Python dependencies
└── README.md        # Project documentation
```

## 👥 Contributors

*   **[Nikhil Jones](https://github.com/nikhil-jones)**
*   **[Rohan7511](https://github.com/Rohan7511)**

## 📄 License

This project is open for educational and creative use.
