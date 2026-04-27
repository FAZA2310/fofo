import os
import re

directory = os.getcwd()

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace lang and dir
        content = content.replace('lang="en" dir="ltr"', 'lang="ar" dir="rtl"')
        
        # Remove lang switcher
        content = re.sub(r'<div class="nav-lang-switcher">[\s\S]*?</div>', '', content)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")
