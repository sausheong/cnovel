#!/usr/bin/env python3
import re
import os
import sys

# Get input file from command line or default
if len(sys.argv) > 1:
    input_file = sys.argv[1]
else:
    input_file = 'seven_relics.txt'

# Derive novel title from file name
novel_title = os.path.splitext(os.path.basename(input_file))[0]

# Detect encoding
encodings = ['utf-8', 'gb18030']
content = None
for enc in encodings:
    try:
        with open(input_file, 'r', encoding=enc) as f:
            content = f.read()
        break
    except UnicodeDecodeError:
        continue

if content is None:
    print("Could not decode the file with utf-8 or gb18030")
    sys.exit(1)

# Split into lines
lines = content.splitlines()

# Extract introduction
intro_lines = []
in_intro = False
intro_end_index = 0
intro_title = "Introduction"
for i, line in enumerate(lines):
    line = line.strip()
    if re.match(r'☆、', line):
        in_intro = True
        intro_title = line
        intro_lines.append(line)
    elif re.match(r'第.+卷：', line):
        intro_end_index = i
        break
    elif in_intro and line:
        intro_lines.append(line)

# Generate intro.html if intro exists
if intro_lines:
    html_content = f'''<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta http-equiv="content-language" content="zh-CN">
<meta name="language" content="Chinese">
<title>{intro_title}</title>
<style>
body {{
    font-family: Garamond, serif;
    font-size: 20px;
}}
</style>
</head>
<body>
<h1>{intro_title}</h1>
'''
    for line in intro_lines:
        html_content += f'<p>{line}</p>\n'
    html_content += '</body>\n</html>'
    with open('intro.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print("Generated intro.html")

# Now, process volumes from intro_end_index
lines = lines[intro_end_index:]

volumes = []
current_volume = None
current_chapter = None

for line in lines:
    line = line.strip()
    if re.match(r'第.+卷：', line):
        if current_volume:
            volumes.append({'name': current_volume, 'chapters': current_volume_chapters})
        current_volume = line
        current_volume_chapters = {}
        current_chapter = None
    elif re.match(r'第.+章', line) or re.match(r'☆、', line):
        if current_volume:
            current_chapter = line
            current_volume_chapters[current_chapter] = []
    elif line:
        if current_volume and current_chapter:
            current_volume_chapters[current_chapter].append(line)

# Append the last volume
if current_volume:
    volumes.append({'name': current_volume, 'chapters': current_volume_chapters})

# Generate HTML for each volume
for i, vol in enumerate(volumes):
    volume_name = vol['name']
    chapters = vol['chapters']
    
    html_content = f'''<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta http-equiv="content-language" content="zh-CN">
<meta name="language" content="Chinese">
<title>{volume_name}</title>
<style>
body {{
    font-family: Garamond, serif;
    font-size: 20px;
}}
</style>
</head>
<body>
<h1>{volume_name}</h1>
'''
    
    for chapter_name, chapter_lines in chapters.items():
        html_content += f'<h2>{chapter_name}</h2>\n'
        for line in chapter_lines:
            html_content += f'<p>{line}</p>\n'
        html_content += '<hr>\n'
    
    html_content += '</body>\n</html>'
    
    filename = f'volume{i+1}.html'
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"Generated {filename}")

# Generate index.html
index_content = f'''<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{novel_title}</title>
</head>
<body>
<h1>{novel_title}</h1>
<ul>
'''
if intro_lines:
    index_content += '<li><a href="intro.html">Introduction</a></li>\n'

for i, vol in enumerate(volumes):
    volume_name = vol['name']
    index_content += f'<li><a href="volume{i+1}.html">{volume_name}</a></li>\n'

index_content += '</ul>\n</body>\n</html>'

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_content)

print("Generated index.html")
