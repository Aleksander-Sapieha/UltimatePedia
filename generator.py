
import json
import os
import markdown

SOURCE = "articles"
OUTPUT = "."

os.makedirs(OUTPUT, exist_ok=True)

search_index = []

for filename in os.listdir(SOURCE):
    if not filename.endswith(".md"):
        continue

    path = os.path.join(SOURCE, filename)

    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    html = markdown.markdown(content, extensions=[
        "tables",
        "fenced_code"
    ])

    title = filename[:-3]

    # Generate HTML
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
</head>
<body>
<article>{html}</article>
</body>
</html>"""

    with open(
        os.path.join(OUTPUT, title + ".html"),
        "w",
        encoding="utf-8"
    ) as file:
        file.write(page)

    # Generate search entry
    search_index.append({
        "title": title,
        "url": title + ".html",
        "content": content
    })

# Save search index
with open(
    os.path.join(OUTPUT, "search-index.json"),
    "w",
    encoding="utf-8"
) as file:
    json.dump(search_index, file, ensure_ascii=False, indent=2)

print("Search index generated!")
