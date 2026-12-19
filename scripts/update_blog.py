"""Atualiza a seção "Do blog" do README com os 3 posts mais recentes do site."""
import re
import urllib.request

SITE = "https://sebastrogers.github.io/"
N = 3

html = urllib.request.urlopen(SITE + "blog.html", timeout=30).read().decode("utf-8")
posts, seen = [], set()
for href, title in re.findall(r'<h2><a href="(posts/[^"]+)">([^<]+)</a></h2>', html):
    if href not in seen:
        seen.add(href)
        posts.append(f"- [{title.strip()}]({SITE}{href})")
if not posts:
    raise SystemExit("nenhum post encontrado em blog.html")

block = "\n".join(posts[:N])
readme = open("README.md", encoding="utf-8").read()
new = re.sub(
    r"(<!-- BLOG-POSTS:START -->\n).*?(\n<!-- BLOG-POSTS:END -->)",
    lambda m: m.group(1) + block + m.group(2),
    readme,
    flags=re.S,
)
open("README.md", "w", encoding="utf-8").write(new)
print(block)
