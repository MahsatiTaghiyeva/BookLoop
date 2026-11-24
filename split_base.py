"""Splits src/templates/index.html into base.html + index.html (run from the BookLoop folder)."""
import re
from pathlib import Path

folder = Path("src/templates")
src = (folder / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")
if src.lstrip().startswith("{% extends"):
    raise SystemExit("index.html artıq base.html-dən istifadə edir, heç nə edilmədi.")

lines = src.split("\n")
l3 = next(l for l in lines if "<head>" in l and "<header" in l)
i3 = lines.index(l3)
head = l3[l3.index("<head>") + 6:l3.index("</head>")]
header = l3[l3.index("<header"):l3.index("<main")]
main_open = re.search(r"<main[^>]*>", l3).group(0)
first = l3[l3.index(main_open) + len(main_open):]
end_main = max(i for i, l in enumerate(lines) if l.strip() == "</main>")
start_footer = next(i for i, l in enumerate(lines) if l.startswith("<footer"))
end_footer = max(i for i, l in enumerate(lines) if l.strip() == "</footer>")
content = first + "\n" + "\n".join(lines[i3 + 1:end_main])
footer = "\n".join(lines[start_footer:end_footer + 1])
body_tag = re.search(r"<body[^>]*>", l3).group(0)

header = header.replace('data-path="home" href="#"', 'data-path="home" href="{{ url_for(\'index\') }}"')
header = header.replace('data-path="user-profile" href="#"',
    'data-path="user-profile" href="{% if current_user.is_authenticated %}#{% else %}{{ url_for(\'auth.login\') }}{% endif %}"')
head = head.replace("</style>", "</style>\n<title>{% block title %}BookLoop — Give Your Books a Second Life{% endblock %}</title>\n"
    "<link rel=\"stylesheet\" href=\"{{ url_for('static', filename='css/style.css') }}\">\n{% block extra_head %}{% endblock %}", 1)

flash = '''<div class="max-w-[1360px] mx-auto px-4 sm:px-6 lg:px-8 pt-4">
{% with messages = get_flashed_messages(with_categories=true) %}{% for category, message in messages %}
<div class="mb-3 rounded-lg border px-4 py-3 text-sm {% if category in ('error', 'danger') %}bg-error-container text-on-error-container border-error{% else %}bg-surface-container-low text-on-surface border-outline-variant{% endif %}" role="alert">{{ message }}</div>
{% endfor %}{% endwith %}
</div>
'''
base = f'''<!DOCTYPE html>
<html lang="en"><head>{head}</head>
{body_tag}
{header}
{main_open}
{flash}{{% block content %}}{{% endblock %}}
</main>
{footer}
{{% block scripts %}}{{% endblock %}}
</body></html>
'''
(folder / "base.html").write_text(base, encoding="utf-8")
(folder / "index.html").write_text(
    '{% extends "base.html" %}\n{% block title %}BookLoop — Give Your Books a Second Life{% endblock %}\n{% block content %}\n'
    + content + "\n{% endblock %}\n", encoding="utf-8")
print("Hazırdır: src/templates/base.html və src/templates/index.html yaradıldı.")
