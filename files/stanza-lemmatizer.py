import stanza, os, pathlib, sys
from pathlib import Path
digraph = str(sys.argv[1])
home = Path.home()
f = open(os.path.abspath(os.path.join(home, "Documents", "Jorkens", "tokens.txt")), "r")
data = f.read()
nonmwt = ['ru', 'bg', 'da', 'en', 'hi', 'hr', 'hu', 'id', 'ja', 'ko', 'la', 'nb', 'nl', 'ro', 'sl', 'sr', 'sv', 'ur', 'vi', 'zh-hans']
if digraph in nonmwt:
    nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,pos,lemma')
else: 
    nlp = stanza.Pipeline(lang=digraph, verbose=False, processors='tokenize,mwt,pos,lemma')
doc = nlp(data)
# print(doc.sentences)
print(*[f'{word.text}\t{word.lemma}' for sent in doc.sentences for word in sent.words if word.text != word.lemma], sep='\n')
