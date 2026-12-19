# Creator Video Skills

**“My ticket was for tomorrow. Someone had already used it.”**

[![Tomorrow’s Ticket. A twelve-second mystery in five shots. Download the full trailer.](assets/ticket.svg)](https://github.com/MaheshMakwanaOfficial/creator-video-skills/raw/refs/heads/main/assets/intro.mp4)

**[↓ Get the 22-second trailer (MP4)](https://github.com/MaheshMakwanaOfficial/creator-video-skills/raw/refs/heads/main/assets/intro.mp4)** &nbsp; · &nbsp; **[Download the full kit](https://github.com/MaheshMakwanaOfficial/creator-video-skills/archive/refs/heads/main.zip)** &nbsp; · &nbsp; [Pick a skill](#choose-a-skill) &nbsp; · &nbsp; [MIT license](LICENSE)

Five shots. One silent beat. A stranger in your seat.

Build your own version with **12 directing skills** for Codex and Claude Code. Then use **Cutboard**, the included offline editor, to try a different ending, time the reveal and export a vertical caption video.

## Change the ending in 30 seconds

1. Download and unzip the kit. Open **[cutboard.html](cutboard.html)** in your browser. *Tomorrow’s Ticket* loads first.
2. Press **Play**. On the last line, replace the caption with **“My seat was still warm.”** Change the shot direction to **“Close · An empty seat”**.
3. Play it again. Try doubling the silence in shot 03. Which version makes the last line land?

![Cutboard showing Tomorrow’s Ticket and the five-shot sequence](assets/cutboard.png)

| Take it into your edit | What you get |
| --- | --- |
| **WebM** | A silent 720 × 1280 video of animated caption cards in supported browsers. Keep the tab visible while it records in real time. |
| **SRT** | Timed subtitles that preserve silent gaps. |
| **CSV** | A shot list with start and end times in milliseconds. |
| **TXT** | An editable script. Paste it back into Cutboard to continue. |

The trailer features custom illustrations, music and editing. Cutboard creates text-based video drafts. It runs offline without an account or API key. Your AI assistant may have its own costs.

## Choose a skill

Each folder contains a standalone `SKILL.md`. Pick one and add “Include a Cutboard block” to your prompt.

| Skill | Try this prompt |
| --- | --- |
| [POV Story](skills/pov-story/SKILL.md) | Turn a found train ticket into a 20-second POV mystery. |
| [3D Explainer Short](skills/mechanism-short/SKILL.md) | Show how a zipper joins two rows of teeth in 25 seconds. |
| [Football Short](skills/football-short/SKILL.md) | Explain a decoy run with three dots and one pass. |
| [What If World](skills/what-if-world/SKILL.md) | What if shadows arrived ten seconds late? |
| [Hero Progression](skills/hero-progression/SKILL.md) | Give a rooftop courier one extra jump every year. |
| [Frontier Story](skills/frontier-story/SKILL.md) | Write a lighthouse journal where the fog hides a second boat. |
| [Archive History](skills/archive-history/SKILL.md) | Build a timeline from my dated photographs and field notes. |
| [Family Archive](skills/family-archive/SKILL.md) | Trace two siblings through a collection of signed letters. |
| [Case Timeline](skills/case-timeline/SKILL.md) | Separate event dates from filing dates in these public records. |
| [Interview Edit](skills/interview-edit/SKILL.md) | Cut a two-minute interview down to a 30-second paper edit. |
| [Court Brief](skills/court-brief/SKILL.md) | Explain what changed in this order and what remains undecided. |
| [Theory Board](skills/theory-board/SKILL.md) | Test two explanations for a missing clock in my sci-fi story. |

![Creator Video Skills — lighthouse at dusk](assets/cover.svg)

## Use with an agent

Copy the individual skill folders you want from `skills/` into your project. Keep each folder name and the `SKILL.md` inside it. If a folder already exists, compare the files before replacing it.

| Agent | Example project path | Start your prompt with |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/frontier-story/SKILL.md` | `$frontier-story` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/frontier-story/SKILL.md` | `/frontier-story` |

Open a new session in the project. For a chat assistant, attach the chosen `SKILL.md` and ask it to follow the instructions. Try this brief.

> Write a 16-second fictional lighthouse journal. Show one boat and two wakes. Use six shots and a silent beat before the reveal. Include a Cutboard block in English.

### The three columns

Paste only the rows into the editor. Use seconds, a visible action, and one caption. A single dash holds the shot without creating a subtitle. Keep extra vertical bars out of the text.

```text
3 | Wide · A single sail in the harbor | At dusk, I counted one boat.
2.5 | Close · Two wakes in the beam | Then I counted the wakes.
2 | Hold · A bell across the water | -
```

More examples &nbsp; [Last Light · 16s](examples/last-light.txt) · [The Decoy · 12s](examples/football.txt) · [Tomorrow’s Ticket · 12s](examples/ticket.txt)

## Before you publish

Read the captions against the actual recording. For documentary work, check quotes against the source, confirm rights to each asset and review identifying details. Keep citations and redaction notes alongside the board.

## Contribute

Have a cut that works better? [Open an issue](https://github.com/MaheshMakwanaOfficial/creator-video-skills/issues) with a short public example, the skill name and the change you would make. Keep private footage and transcripts out of reports.

To check timing, exports and the bundled examples, run `node tests/cutboard.test.cjs` with Node.js 18 or newer. The editor itself needs only a browser.

If this helped you plan a video, **star the repository** so you can find it for your next edit.

Built by [Mahesh Makwana](https://github.com/MaheshMakwanaOfficial) · [MIT](LICENSE)
