# ATM GUI Simulator

A desktop ATM interface prototype built with Python and `Tkinter` as an early OOP and GUI learning project. The UI simulates the visual layout and initial user flow of an Iranian bank ATM in **Persian**.

> **Project Status:** Early learning prototype (work in progress). The initial screens and on-screen keypad interaction are implemented, while transaction logic and navigation beyond the main menu are not yet connected.

## Overview

This project recreates an ATM screen using custom image assets for the machine frame, background, side arrow buttons, and numeric keypad. Users can move from the language selection screen to the PIN entry screen, enter a masked PIN via the on-screen keypad, and reach the main menu layout.

## Demo

![ATM Simulator Demo](screenshots/demo.png)

*Add 1–2 screenshots (for example, the language selection and PIN entry screens) inside a `screenshots/` folder so visitors can preview the interface without running it locally.*

## Implemented Features

- **Full-screen ATM layout:** Displays a resized ATM background (`atm1.png`), side arrow buttons (`arrowL1.png`, `arrowR1.png`), an image-based numeric keypad, and a top-left **Quit** button.
- **Language selection screen (`page1`):** Displays bilingual prompts (`فارسی` / `English`). Clicking the top-right arrow button next to **فارسی** opens the PIN entry screen.
- **PIN entry screen (`page2`):**
  - Masked password input (`*`) controlled by the on-screen keypad (`0`–`9`, `00`, `000`, `Clear`, `Enter`).
  - **Demo PIN:** `1111`
  - Shows a temporary Persian error message (`رمز عبور اشتباه است`) for 2 seconds when an incorrect PIN is entered, then clears the field.
- **Main menu layout (`page3`):** Visual layout containing 8 Persian transaction options (fixed and custom withdrawals, fund transfer & installments, bill payments, balance inquiry, and mobile top-up).
- **Receipt screen layout (`page4`):** Separate receipt selection view (`دریافت رسید`, `عدم دریافت رسید`, `بازگشت به صفحه قبل`) defined in code, though not yet wired to the main menu buttons.

## Tech Stack

- **Language:** Python 3
- **GUI Framework:** `Tkinter` (`ttk`, `Canvas`, `Toplevel`)
- **Image Processing:** `Pillow` (`PIL.Image`, `PIL.ImageTk`)

## Repository Structure

```text
atm-gui-simulator/
├── atm_gui.py
├── requirements.txt
├── .gitignore
├── README.md
├── screenshots/
│   └── demo.png
└── (19 image asset files listed below)
```

## Required Image Assets

Keep the following 19 image files in the same directory as `atm_gui.py` (filenames are case-sensitive on Linux/macOS):

- **Backgrounds:** `atm1.png`, `saderat1.png`
- **Keypad digits:** `num0.png`, `num00.png`, `num000.png`, `num1.png`–`num9.png`
- **Keypad controls:** `clear.png`, `cancel.png`, `Enter.png` *(capital `E`)*
- **Side arrows:** `arrowL1.png`, `arrowR1.png`

## Prerequisites

- **Python 3.x**
- **`tkinter`:** Included with standard Python installations on Windows and macOS. On Ubuntu/Debian, install it via:
  ```bash
  sudo apt-get install python3-tk
  ```
- **Optional Persian fonts:** `BNazanin`, `Far_Bank`, `Far.BankRegular`, and `ABankRegular` (if not installed, Tkinter falls back to default system fonts).

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/padina13/atm-gui-simulator.git](https://github.com/padina13/atm-gui-simulator.git)
   cd atm-gui-simulator
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python atm_gui.py
   ```

### Usage

1. On the language selection screen, click the top-right arrow button next to **فارسی**.
2. Enter the demo PIN **`1111`** using the on-screen numeric keypad.
3. Press **Enter** to open the main menu layout.
4. Click the **Quit** button in the top-left corner to exit the application.

## Known Limitations

- Main menu (`page3`) buttons are currently commented out and do not navigate to `page4` or execute transactions.
- The **English** language flow and the **Cancel** keypad button are not yet connected.
- In `page4`, the prompt text currently targets `canvas2` instead of `canvas4`.
- Pressing **Clear** when the PIN field is empty does not guard against an empty string length (`c == 0`).
- Keypad placement and overlay coordinates use fixed pixel offsets tuned for a specific screen resolution.
- The demo PIN (`1111`) is hardcoded, and the **Quit** button exits via `os._exit(1)` instead of `self.root.destroy()`.
- `pygame` and `tkinter.messagebox` are imported in the initial version without active usage.

## Planned Improvements

- Refactor repetitive keypad handlers (`insert0`–`insert9`) into a single parameterized method using callbacks.
- Switch views within a single window/frame instead of stacking `Toplevel` windows.
- Separate ATM state and transaction logic (balance, withdrawals, receipts) from the GUI layer.
- Make widget coordinates and resizing responsive across different screen resolutions.
- Move the PIN and asset paths into configuration and connect the English flow and Cancel button.

## Author

**Padina Farokhian** — [GitHub](https://github.com/padina13)