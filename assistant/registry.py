from actions.apps import (
    open_chrome,
    open_notepad,
    open_calculator,
    open_explorer,
)

COMMANDS = {
    "chrome": (open_chrome, "Opening Chrome."),
    "notepad": (open_notepad, "Opening Notepad."),
    "calculator": (open_calculator, "Opening Calculator."),
    "calc": (open_calculator, "Opening Calculator."),
    "explorer": (open_explorer, "Opening File Explorer."),
    "files": (open_explorer, "Opening File Explorer."),
}