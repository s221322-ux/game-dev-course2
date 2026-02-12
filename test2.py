#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


PROJECT_CARD = '''
<article class="project-card">
  {image}
  <h3><a href="{link}" target="_blank">{title}</a></h3>
  <p class="desc">{description}</p>
  <p class="tags">{tags}</p>
</article>
'''


def render_projects(projects):
    parts = []
    for p in projects:
        img = ''
        if p.get('image'):
            img = f'<img src="{p.get("image")}" alt="{p.get("title")}" class="thumb"/>'
        tags = ', '.join(p.get('tags', []))
        parts.append(PROJECT_CARD.format(image=img, link=p.get('link','#'), title=p.get('title','Untitled'), description=p.get('description',''), tags=tags))
    return '\n'.join(parts)


def main():
    parser = argparse.ArgumentParser(description='Generate a simple portfolio HTML from JSON')
    parser.add_argument('--input', '-i', default='projects.json', help='projects JSON file')
    parser.add_argument('--template', '-t', default='templates/index_template.html', help='HTML template')
    parser.add_argument('--css', '-c', default='static/styles.css', help='CSS path to include')
    parser.add_argument('--output', '-o', default='index.html', help='output HTML file')
    args = parser.parse_args()

    inp = Path(args.input)
    tmpl = Path(args.template)
    out = Path(args.output)

    if not inp.exists():
        print(f'Input file not found: {inp}')
        return
    if not tmpl.exists():
        print(f'Template file not found: {tmpl}')
        return

    data = json.loads(inp.read_text(encoding='utf-8'))
    projects = data.get('projects', [])

    projects_html = render_projects(projects)

    template_text = tmpl.read_text(encoding='utf-8')
    html = template_text.replace('{{PROJECTS}}', projects_html).replace('{{CSS_PATH}}', args.css)

    out.write_text(html, encoding='utf-8')
    print(f'Wrote {out.resolve()}')


if __name__ == '__main__':
    main()
