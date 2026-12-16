"""Gera previa-jessica-moraes.html: o site inteiro em um arquivo só (rode depois do npm run build)."""
import re, base64, os
d = 'dist/'
html = open(d + 'index.html').read()
mimes = {'.webp': 'image/webp', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2'}
def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, 'rb').read()).decode()
def inline_urls(text):
    def rep(m):
        p = m.group(2); full = d + p.lstrip('/'); ext = os.path.splitext(p)[1]
        if os.path.exists(full) and ext in mimes:
            return m.group(1) + b64(full, mimes[ext]) + m.group(3)
        return m.group(0)
    return re.sub(r'''(["'(])(/(?:img|assets)/[^"')]+|/favicon\.svg|/og\.jpg)(["')])''', rep, text)
for href in re.findall(r'<link rel="stylesheet"[^>]*href="([^"]+)"[^>]*>', html):
    css = inline_urls(open(d + href.lstrip('/')).read())
    tag = re.search(r'<link rel="stylesheet"[^>]*href="' + re.escape(href) + r'"[^>]*>', html).group(0)
    html = html.replace(tag, '<style>' + css + '</style>')
for src in re.findall(r'<script type="module" crossorigin src="([^"]+)"></script>', html):
    js = open(d + src.lstrip('/')).read().replace('</script', '<\\/script')
    html = html.replace(f'<script type="module" crossorigin src="{src}"></script>', '')
    html = html.replace('</body>', '<script type="module">' + js + '</script></body>')
html = re.sub(r'<link rel="modulepreload"[^>]*>', '', html)
html = inline_urls(html)
open('previa-jessica-moraes.html', 'w').write(html)
print(len(html) // 1024, 'KB')
