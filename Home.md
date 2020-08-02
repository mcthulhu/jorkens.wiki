Welcome to the Jorkens wiki!

# Current issues to work on

* When Jorkens is first run, a few SQLite errors appear while the database is being created, but Jorkens should run OK after that, and those errors will not appear when Jorkens is run thereafter. It's disconcerting for a new user, however. 
* handling extremely large data sets as a single file is problematic; Jorkens should use SAX for parsing large XML files
* concordance search results are currently limited to 100, because of memory issues with retrieving and loading very large numbers of results at once; Jorkens should do some sort of lazy loading or use offsets to bring in additional portions of the database results
* add a tabular edit view for the glossary/dictionary and translation memory databases
* add an option to export the translation memory
* allow filtering search results and the library view with tags
* add a tool bar with icons, and add a lot more keyboard shortcuts
* adding a clock timer to measure time spent reading
* include context when adding a new word to the glossary (automatically extend the selection to get the complete sentence)
* add theme support
* need to find a better way to track each book's current reading location, especially when switching books; a database might be more scalable than localStorage
* need to debounce selection so glossary lookup isn't triggered repeatedly while moving the mouse

# Tips

* Shared Anki decks from https://ankiweb.net/shared/decks/ can be used to populate both the glossary and TM (parallel sentence) databases, depending on whether the decks represent vocabulary items or collections of sentences. After importing them into Anki, export them again to a text file; the "Notes in plain text" format seems to work well. This should yield a text file with one pair per line, with the fields separated by tabs. Make sure that the first column is the foreign language. Caveat: shared Anki decks vary in size and quality. 
* If you have a glossary or dictionary in an Excel spreadsheet format, copying adjacent columns into a text file (e.g. in Notepad) should also produce a usable tab-delimited text file. 
 * A good source for translation memory (TMX) files to import into Jorkens to support concordance searches is OPUS at http://opus.nlpl.eu/index.php. It has downloadable TMX files for many language pairs from publicly available sources, including UN and EU documents, Global Voices, and movie subtitles. https://farkastranslations.com/bilingual_books.php has a number of classic literary works in multiple languages, in a format that can be converted into TMX files fairly easily. 
* Jorkens can accept reversed TMX files as well, e.g., if the user's native language is set to "en," then de-en.tmx and en-de.tmx should be imported the same way regardless of direction. 
* Until there are built-in options to edit the data, a SQLite editor like DB Browser can be used to edit database records; the database can be found in My Documents\Jorkens\db

# Future goals and planned features (this list will probably grow)

* add search and annotation support
* support additional ebook formats, possibly by first converting them to epubs
* generating word frequency lists from entire books or sets of books in the same language (possibly accumulating them over time in a database)
* allow running Python scripts against part or all of the book's text for more sophisticated text analysis, if desired (e.g. with NLTK or Spacy)
* an unobtrusive audio player to play audiobooks from .mp3 files or YouTube while reading
* an appropriate parallel-text presentation generated from two versions of the same book in different languages
* text segmentation into sentences, and TF/IDF weighting of words and multiword ngrams, to support key word and phrase extraction
* add a database to track time, reading speed, number of words looked up per page (for example), and any other statistics that could help measure improvement over time, with appropriate graphs
* show a measure of reading difficulty, at least in terms of vocabulary size and frequency level
* look into useful Chrome extensions that could be incorporated, especially for Japanese






