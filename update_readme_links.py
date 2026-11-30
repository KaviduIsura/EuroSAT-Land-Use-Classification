import os

readme_path = 'eurosat-cw1/README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    text = f.read()

links_section = """
## 🔗 Project & Submission Links

* **Demonstration Video:** [Google Drive Video Link](https://drive.google.com/file/d/1RjGWZ38y6NRWB9XuY0VWC1I8HsutZUzg/view?usp=sharing)
* **GitHub Repository:** [https://github.com/KaviduIsura/EuroSAT-Land-Use-Classification](https://github.com/KaviduIsura/EuroSAT-Land-Use-Classification)

---
"""

if '## 🔗 Project & Submission Links' not in text:
    # Insert right after the header block
    header_end = text.find('---')
    if header_end != -1:
        text = text[:header_end] + links_section + text[header_end + 3:]
    else:
        text = links_section + text
    
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Updated eurosat-cw1/README.md with links.')
else:
    print('Links already in README.md')

