from pathlib import Path
from html.parser import HTMLParser

class ErrParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
    def error(self, message):
        self.errors.append(message)

files = ['index.html', 'services.html', 'contact.html']
for fname in files:
    path = Path(r'c:/Users/buggs/Desktop/cleaning service') / fname
    text = path.read_text(encoding='utf-8', errors='replace')
    parser = ErrParser()
    try:
        parser.feed(text)
    except Exception as e:
        parser.errors.append(str(e))
    print(fname, 'errors:', len(parser.errors))
    for err in parser.errors[:20]:
        print(' -', err)
    print('---')
