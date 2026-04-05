import webbrowser
import urllib.parse
from datetime import datetime

class LegalScraper:
    def __init__(self):
        self.history = []

    def search_case(self, case, open_browser=True):
        url = f"https://en.wikipedia.org/w/index.php?search={urllib.parse.quote(case.strip())}"
        rec = {
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'case': case,
            'url': url
        }
        self.history.append(rec)
        
        if open_browser:
            try:
                webbrowser.open(url)
                rec['status'] = 'Browser opened (Wikipedia)'
            except Exception as e:
                rec['status'] = f'Error: {str(e)}'
        else:
            rec['status'] = 'URL generated'
            
        return rec
