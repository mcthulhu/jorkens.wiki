### multi-rake.py

note - multi-rake is a Python module to extract key phrases from text; in this example, the language is hardcoded to 'es' and the number of results to be returned is set at 50

`import os, pathlib, sys`

`from multi_rake import Rake`

`from pathlib import Path`

`home = Path.home()`

`f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "bookText.txt")), "r")`

`text_es = f.read()`

`rake = Rake()`

`keywords = rake.apply(text_es)`

`print(keywords[:50])`

`sys.stdout.flush()`

