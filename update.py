import os, re, datetime
import xml.etree.ElementTree as ET
import requests

USER = os.environ["GH_USER"]
TOKEN = os.environ.get("GITHUB_TOKEN")
HEADERS = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}
FEED_URL = os.environ.get("FEED_URL", "").strip()  # optional RSS feed for posts


def replace(text, tag, body):
    pattern = rf"<!--{tag}:START-->.*?<!--{tag}:END-->"
    new = f"<!--{tag}:START-->\n{body}\n<!--{tag}:END-->" if "\n" in body or tag != "UPDATED" \
        else f"<!--{tag}:START-->{body}<!--{tag}:END-->"
    return re.sub(pattern, lambda _: new, text, flags=re.S)


def repos():
    r = requests.get(
        f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=15",
        headers=HEADERS, timeout=20,
    )
    r.raise_for_status()
    items = [x for x in r.json() if not x["fork"] and x["name"].lower() != USER.lower()][:5]
    return "\n".join(
        f"- [**{x['name']}**]({x['html_url']}) — {x['description'] or 'No description'}"
        f"{' · `' + x['language'] + '`' if x['language'] else ''} · ⭐ {x['stargazers_count']}"
        for x in items
    ) or "_Nothing yet._"


def activity():
    r = requests.get(
        f"https://api.github.com/users/{USER}/events/public?per_page=50",
        headers=HEADERS, timeout=20,
    )
    r.raise_for_status()
    out = []
    for e in r.json():
        repo = e["repo"]["name"]
        link = f"https://github.com/{repo}"
        t, p = e["type"], e.get("payload", {})
        if t == "PushEvent":
            n = p.get("size") or len(p.get("commits", [])) or 1
            out.append(f"- 🔨 Pushed {n} commit(s) to [{repo}]({link})")
        elif t == "PullRequestEvent":
            out.append(f"- 🔀 {p.get('action', 'updated').title()} a PR in [{repo}]({link})")
        elif t == "IssuesEvent":
            out.append(f"- 🐛 {p.get('action', 'updated').title()} an issue in [{repo}]({link})")
        elif t == "CreateEvent" and p.get("ref_type") == "repository":
            out.append(f"- ✨ Created [{repo}]({link})")
        elif t == "WatchEvent":
            out.append(f"- ⭐ Starred [{repo}]({link})")
        elif t == "ForkEvent":
            out.append(f"- 🍴 Forked [{repo}]({link})")
        if len(out) == 6:
            break
    return "\n".join(out) or "_No recent public activity._"


def posts():
    if not FEED_URL:
        return "_Add a feed URL in the workflow to show posts here._"
    r = requests.get(FEED_URL, timeout=20)
    r.raise_for_status()
    root = ET.fromstring(r.content)
    items = root.findall(".//item")[:5]
    return "\n".join(f"- [{i.findtext('title')}]({i.findtext('link')})" for i in items) \
        or "_No posts yet._"


def safe(fn):
    try:
        return fn()
    except Exception as exc:  # keep one failing section from breaking the rest
        print(f"{fn.__name__} failed: {exc}")
        return None


with open("README.md", encoding="utf-8") as f:
    text = f.read()

for tag, fn in (("REPOS", repos), ("ACTIVITY", activity), ("POSTS", posts)):
    body = safe(fn)
    if body is not None:
        text = replace(text, tag, body)

stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
text = replace(text, "UPDATED", stamp)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)
