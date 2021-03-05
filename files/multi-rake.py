import os, pathlib, sys
import PySimpleGUI as sg

from multi_rake import Rake
from pathlib import Path
home = Path.home()
f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "bookText.txt")), "r")
text_es = f.read()
rake = Rake()
keywords = rake.apply(text_es)
print(keywords[:50])
output = "\n".join(str(item) for item in keywords[:50])
sys.stdout.flush()
layout = [[sg.Text(output)],
          [sg.Button('Ok'), sg.Button('Quit')]]
window = sg.Window('Key phrases found by multi-rake', layout)
while True:
    event, values = window.read()
    # See if user wants to quit or window was closed
    if event == sg.WINDOW_CLOSED or event == 'Quit':
        break
window.close()