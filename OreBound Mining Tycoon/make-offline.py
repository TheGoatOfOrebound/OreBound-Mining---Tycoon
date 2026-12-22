# Makes index.html fully self-contained by embedding the three.js library.
# Run on a computer with internet:  python3 make-offline.py
import urllib.request, re
URL = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"
html = open("index.html", encoding="utf8").read()
js = urllib.request.urlopen(URL).read().decode("utf8")
tag = '<script src="' + URL + '"></script>'
if tag not in html:
    raise SystemExit("Could not find the three.js script tag (already inlined?)")
open("index-offline.html", "w", encoding="utf8").write(html.replace(tag, "<script>" + js + "</script>"))
print("Wrote index-offline.html (works with no internet)")
