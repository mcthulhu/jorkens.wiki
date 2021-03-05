import stanza, os, pathlib, sys
from io import StringIO
import PySimpleGUI as sg
from pathlib import Path
old_stdout = sys.stdout
result = StringIO()
sys.stdout = result
digraph = str(sys.argv[1])
home = Path.home()
f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "selection.txt")), "r")
data = f.read()
nonmwt = ['ru', 'bg', 'da', 'en', 'hi', 'hr', 'hu', 'id', 'ja', 'ko', 'la', 'nb', 'nl', 'ro', 'sl', 'sr', 'sv', 'ur', 'vi', 'zh-hans']
if digraph in nonmwt:
    nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,pos,lemma,depparse')
else: 
    nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,mwt,pos,lemma,depparse')
doc = nlp(data)
print(*[f'id: {word.id}\tword: {word.text}\thead id: {word.head}\thead: {sent.words[word.head-1].text if word.head > 0 else "root"}\tdeprel: {word.deprel}' for sent in doc.sentences for word in sent.words], sep='\n')
sys.stdout = old_stdout
result_string = result.getvalue()
layout = [[sg.Text(result_string)],
          [sg.Button('Ok'), sg.Button('Quit')]]
window = sg.Window('Syntax', layout)
while True:
    event, values = window.read()
    # See if user wants to quit or window was closed
    if event == sg.WINDOW_CLOSED or event == 'Quit':
        break
window.close()