import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")
ISSUE_REPO = os.getenv("GITHUB_REPOSITORY")

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json"
}

BASE_URL = "https://api.github.com"

def create_issue(title, body):
    """Create a GitHub issue with the given title and body."""
    payload = {
        "title": title,
        "body": body,
        "labels": ["newsletter"]
    }

    r = requests.post(
        f"{BASE_URL}/repos/{ISSUE_REPO}/issues",
        headers=HEADERS,
        json=payload
    )

    if r.status_code == 201:
        print("Issue created:", r.json()["html_url"])
    else:
        print("Issue creation failed:", r.text)

if __name__ == "__main__":
    # The exact content provided in the issue for 2026-11-22
    newsletter_body = """# StarGazer Weekly Newsletter
Generated 2026-11-22

## Trending by network
- [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) (4 stars)
- [MSNightmare/FastUnlock](https://github.com/MSNightmare/FastUnlock) (3 stars)
- [Hinln/ARTEX](https://github.com/Hinln/ARTEX) (2 stars)
- [spwhitton/git-remote-gcrypt](https://github.com/spwhitton/git-remote-gcrypt) (1 stars)
- [ninjahawk/livenerf](https://github.com/ninjahawk/livenerf) (1 stars)
- [nukeratframework/nukerat](https://github.com/nukeratframework/nukerat) (1 stars)
- [OpenSenseNova/SenseNova-Loop](https://github.com/OpenSenseNova/SenseNova-Loop) (1 stars)
- [simoarpe/ziggity](https://github.com/simoarpe/ziggity) (1 stars)
- [davnotdev/two-snake-asm](https://github.com/davnotdev/two-snake-asm) (1 stars)
- [smoovplay/smoovplay](https://github.com/smoovplay/smoovplay) (1 stars)

## Trending by topic
- `offensive-security` (4)
- `penetration-testing` (4)
- `bug-bounty` (4)
- `pentesting` (3)
- `red-team` (3)

## Shared-interest repos
- [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red)
- [mattpocock/skills](https://github.com/mattpocock/skills)
- [postech-compsec/GAP](https://github.com/postech-compsec/GAP)
- [usestrix/strix](https://github.com/usestrix/strix)

## Weak-signal discovery repos

## Recent activity
- yuto0226 starred [yuto0226/notes](https://github.com/yuto0226/notes)
- yuto0226 starred [yuto0226/slides](https://github.com/yuto0226/slides)
  > Talks given, as Slidev decks
- yuto0226 starred [yuto0226/slidev-tmpl](https://github.com/yuto0226/slidev-tmpl)
  > Personal Slidev themes and the decks built on them
- LunFengChen starred [zhuzhu-Top/xdec](https://github.com/zhuzhu-Top/xdec)
- stevenyu113228 starred [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)
  > ARTEX - AI autonomous penetration testing system (English translation; upstream: Autumn-27/ARTEX, AGPL-3.0)
  `ai` `ai-agents` `autonomous-agents`
- Vasco0x4 starred [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)
  > ARTEX - AI autonomous penetration testing system (English translation; upstream: Autumn-27/ARTEX, AGPL-3.0)
  `ai` `ai-agents` `autonomous-agents`
- Dinlon5566 starred [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)
  > A Claude Code skill bundle for bug hunting and external red-team work - 82 skills, 15 slash commands, 681 disclosed-report patterns curated across 24 core vulnerability classes, plus enterprise identity + infrastructure attack matrices.
  `ai-security` `anthropic` `application-security`
- CX330Blake starred [postmanlabs/httpbin](https://github.com/postmanlabs/httpbin)
  > HTTP Request & Response Service, written in Python + Flask.
  `api` `http` `http-server`
- yuto0226 starred [wavestone-cdt/EDRSandblast](https://github.com/wavestone-cdt/EDRSandblast)
- zeze-zeze starred [MSNightmare/FastUnlock](https://github.com/MSNightmare/FastUnlock)
  > FastUnlock : Windows Narrator LockScreen Bypass 0day Vulnerability
- 1chooo starred [nmloc/gh-achievements](https://github.com/nmloc/gh-achievements)
  > GitHub achievements progress checker: all badges, tiers and next-tier counts, verified against GitHub. gh CLI extension, no token.
  `achievements` `cli` `developer-tools`
- LunFengChen starred [tiwe0/runidbg](https://github.com/tiwe0/runidbg)
  > High-performance Android ARM64 .so emulator, zero-copy binary tracer, QuickJS engine, async multi-core RPC & MCP server in pure Rust
  `android` `arm64` `binary-analysis`
- CX330Blake starred [0xdnd/ctf-tracker](https://github.com/0xdnd/ctf-tracker)
  > Free offline CTF tracker for HackTheBox & TryHackMe — OSCP/CPTS/CRTO exam simulator, writeups, cheatsheets.
  `capture-the-flag` `cheatsheet` `cpts`
- MuMuuuu starred [MSNightmare/FastUnlock](https://github.com/MSNightmare/FastUnlock)
  > FastUnlock : Windows Narrator LockScreen Bypass 0day Vulnerability
- YJK0805 starred [Hinln/ARTEX](https://github.com/Hinln/ARTEX)
  > ARTEX 源码备份：基于 Autumn-27/ARTEX v0.3.15，保留原始提交历史与 AGPL-3.0 许可证。
- YJK0805 starred [M"""
    
    create_issue("StarGazer Newsletter — 2026-11-22", newsletter_body)
