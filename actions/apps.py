import subprocess


def open_chrome():
    subprocess.Popen("start chrome", shell=True)


def open_vscode():
    subprocess.Popen("code", shell=True)


def open_notepad():
    subprocess.Popen("notepad", shell=True)


def open_calculator():
    subprocess.Popen("calc", shell=True)


def open_explorer():
    subprocess.Popen("explorer", shell=True)