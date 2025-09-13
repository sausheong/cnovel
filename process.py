#!/usr/bin/env python3
import re
import os
import json
import sys

# Load config from config.json
try:
    with open('config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
except FileNotFoundError:
    print("config.json not found")
    sys.exit(1)

input_file = config.get('input_file', 'seven_relics.txt')
encodings = config.get('encodings', ['utf-8', 'gb18030'])
font_family = config.get('font_family', 'Garamond, serif')
font_size = config.get('font_size', '20px')
chapter_pattern = config.get('chapter_pattern', r'正文第.+章')
intro_pattern = config.get('intro_pattern', r'☆、')
output_dir = config.get('output_dir', 'ghost_candle')

# Derive novel title from file name
novel_title = os.path.splitext(os.path.basename(input_file))[0]

# Detect encoding
content = None
for enc in encodings:
    try:
        with open(input_file, 'r', encoding=enc) as f:
            content = f.read()
        break
    except UnicodeDecodeError:
        continue

if content is None:
    print(f"Could not decode the file with {encodings}")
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
    if re.match(intro_pattern, line):
        in_intro = True
        intro_title = line
        intro_lines.append(line)
    elif re.match(chapter_pattern, line):
        intro_end_index = i
        break
    elif in_intro and line:
        intro_lines.append(line)

# Create directory
os.makedirs(output_dir, exist_ok=True)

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
    font-family: {font_family};
    font-size: {font_size};
}}
</style>
</head>
<body>
<h1>{intro_title}</h1>
'''
    for line in intro_lines:
        html_content += f'<p>{line}</p>\n'
    html_content += '</body>\n</html>'
    with open(f'{output_dir}/intro.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"Generated {output_dir}/intro.html")

# Now, process chapters from intro_end_index
lines = lines[intro_end_index:]

chapters = []
current_chapter = None
current_content = []

for line in lines:
    line = line.strip()
    if re.match(chapter_pattern, line):
        if current_chapter:
            chapters.append({'name': current_chapter, 'content': current_content})
        current_chapter = line
        current_content = []
    elif line:
        if current_chapter:
            current_content.append(line)

# Append the last chapter
if current_chapter:
    chapters.append({'name': current_chapter, 'content': current_content})

# Generate HTML for each chapter
for i, chapter in enumerate(chapters):
    chapter_name = chapter['name']
    content_lines = chapter['content']
    
    html_content = f'''<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta http-equiv="content-language" content="zh-CN">
<meta name="language" content="Chinese">
<title>{chapter_name}</title>
<style>
body {{
    font-family: {font_family};
    font-size: {font_size};
}}
</style>
</head>
<body>
<h1>{chapter_name}</h1>
'''
    
    for line in content_lines:
        html_content += f'<p>{line}</p>\n'
    
    html_content += '</body>\n</html>'
    
    filename = f'chapter{i+1}.html'
    with open(f'{output_dir}/{filename}', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"Generated {output_dir}/{filename}")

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

for i, chapter in enumerate(chapters):
    chapter_name = chapter['name']
    index_content += f'<li><a href="chapter{i+1}.html">{chapter_name}</a></li>\n'

index_content += '</ul>\n</body>\n</html>'

with open(f'{output_dir}/index.html', 'w', encoding='utf-8') as f:
    f.write(index_content)

print(f"Generated {output_dir}/index.html")
