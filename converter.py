import csv
from jinja2 import Environment, FileSystemLoader, select_autoescape
from datetime import datetime

env = Environment(
    loader=FileSystemLoader("."),
    autoescape=select_autoescape()
)

bookmarkfile = 'bookmarks.csv'
templatefile = 'bookmark-template.html.j2'

bookmarks = []
with open(bookmarkfile, encoding='utf-8-sig') as bf:
    reader = csv.DictReader(bf, delimiter=',', quotechar='"')
    for row in reader:
        bookmarks.append(row)
template = env.get_template(templatefile)

for entry in bookmarks:
    unixdate = "{:.0f}".format(datetime.strptime(entry['Created'], '%B %d, %Y %I:%M %p').timestamp()) # the Netscape HTML bookmark standard wants UNIX timestamps
    entry.update({"Created": unixdate})

print(template.render(bookmarks = bookmarks))