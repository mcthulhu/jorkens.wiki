Jorkens exposes three or four plain text files that can be used by Python scripts: bookText.txt, chapterText.txt, and tokens.txt, which should list the current tokens/words in the current chapter, one per line. If text has been selected, you'll also see selection.txt. 

### stanza-lemmatizer.py
note - this script, which should be placed in the Documents/Jorkens/Python folder, allows Jorkens to use Stanford's Stanza lemmatizer to supplement or replace TreeTagger (Stanza supports more languages). To take advantage of this you will need to install stanza ("pip install stanza") and then in Python download the language data for the languages you want to use, e.g. "import stanza" and then "stanza.download('es')." 

`import stanza, os, pathlib, sys`

`from pathlib import Path`

`digraph = str(sys.argv[1])`

`home = Path.home()`

`f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "tokens.txt")), "r")`

`data = f.read()`

nonmwt = ['ru', 'bg', 'da', 'en', 'hi', 'hr', 'hu', 'id', 'ja', 'ko', 'la', 'nb', 'nl', 'ro', 'sl', 'sr', 'sv', 'ur', 'vi', 'zh-hans']

if digraph in nonmwt:

    nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,pos,lemma')

else: 

    nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,mwt,pos,lemma')

`doc = nlp(data)`

`print(*[f'{word.text}\t{word.lemma}' for sent in doc.sentences for word in sent.words if word.text != word.lemma], sep='\n')`


### multi-rake.py

note - multi-rake is a Python module to extract key phrases from text; in this example, the language is hardcoded to 'es' and the number of results to be returned is set at 50

`import os, pathlib, sys`

`import PySimpleGUI as sg`

`from multi_rake import Rake`

`from pathlib import Path`

`home = Path.home()`

`f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "bookText.txt")), "r")`

`text_es = f.read()`

`rake = Rake()`

`keywords = rake.apply(text_es)`

`print(keywords[:50])`

`sys.stdout.flush()`

`layout = [[sg.Text(output)],`

          `[sg.Button('Ok'), sg.Button('Quit')]]`

`window = sg.Window('Key phrases found by multi-rake', layout)`

`while True:`

    `event, values = window.read()`

    `if event == sg.WINDOW_CLOSED or event == 'Quit':`

        `break`

`window.close()`

### stanza-syntactic-dependency-parsing.py

`import stanza, os, pathlib, sys`

`from io import StringIO`

`import PySimpleGUI as sg`

`from pathlib import Path`

`old_stdout = sys.stdout`

`result = StringIO()`

`sys.stdout = result`

`digraph = str(sys.argv[1])`

`home = Path.home()`

`f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "selection.txt")), "r")`

`data = f.read()`

`nonmwt = ['ru', 'bg', 'da', 'en', 'hi', 'hr', 'hu', 'id', 'ja', 'ko', 'la', 'nb', 'nl', 'ro', 'sl', 'sr', 'sv', 'ur', 'vi', 'zh-hans']`

`if digraph in nonmwt:`

    `nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,pos,lemma,depparse')`

`else: `

    `nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,mwt,pos,lemma,depparse')`

`doc = nlp(data)`

`print(*[f'id: {word.id}\tword: {word.text}\thead id: {word.head}\thead: {sent.words[word.head-1].text if word.head > 0 else "root"}\tdeprel: {word.deprel}' for sent in doc.sentences for word in sent.words], sep='\n')`

`sys.stdout = old_stdout`

`result_string = result.getvalue()`

`layout = [[sg.Text(result_string)],`

          `[sg.Button('Ok'), sg.Button('Quit')]]`

`window = sg.Window('Syntax', layout)`

`while True:`

    `event, values = window.read()`

    `# See if user wants to quit or window was closed`

    `if event == sg.WINDOW_CLOSED or event == 'Quit':`

        `break`

`window.close()`

