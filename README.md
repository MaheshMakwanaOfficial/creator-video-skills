<h1 align="center">Creator Video Skills</h1>

<p align="center"><strong>12 video styles. One prompt. Your next cut.</strong></p>
<p align="center"><a href="#quick-start">Quick Start</a> · <a href="#install">Install</a> · <a href="#choose-a-skill">12 Skills</a> · <a href="#faq">FAQ</a> · <a href="https://github.com/MaheshMakwanaOfficial/creator-video-skills/issues">Community</a></p>

<p align="center"><a href="https://github.com/MaheshMakwanaOfficial/creator-video-skills/raw/refs/heads/main/assets/showreel.mp4"><strong>↓ Download the 40-second showreel with sound</strong></a></p>

[![Creator Video Skills showreel with real project clips and sample prompts](assets/showreel.webp)](https://github.com/MaheshMakwanaOfficial/creator-video-skills/raw/refs/heads/main/assets/showreel.mp4)

A call from your future self. A cabin buried in snow. A boat lift that turns like a wheel.

Explore excerpts from my finished projects, then use the matching skill to plan a story of your own. **Cutboard** turns timed text and still images into a silent video draft, subtitles and an editable shot list.

**[Download the kit (ZIP)](https://github.com/MaheshMakwanaOfficial/creator-video-skills/archive/refs/heads/main.zip)** · [Get the showreel (MP4)](https://github.com/MaheshMakwanaOfficial/creator-video-skills/raw/refs/heads/main/assets/showreel.mp4) · [Star on GitHub ↗](https://github.com/MaheshMakwanaOfficial/creator-video-skills)

## Quick start

1. Download the kit, unzip it and open `index.html` in Chrome or Edge. No terminal is needed.
2. Pick a video in **Style player**. Choose **ChatGPT** under **Copy for** and press **Copy**. Paste into ChatGPT. To use the full guide, attach the corresponding `skills/<name>/SKILL.md` from the ZIP. For Codex or Claude Code, [install a skill](#install) first and select the matching assistant.
3. Change the story idea or duration. Copy just the shot rows from the reply, without headings or the surrounding code fences.
4. Click **New board** under the player and paste the rows into **Script**. Press **Play**. Select a shot, use **+ Still** to add an image, then choose **9:16** for Shorts or **16:9** for landscape.
5. Export **WebM** for a silent preview or use **SRT** and **CSV** in your editor. Use **Save TXT** before closing the tab. Keep your original images separately.

**Try it without AI.** Open `cutboard.html` and play *Tomorrow’s Ticket*. Shorten the pause in shot 03 and see how it changes the reveal.

[![Cutboard with the storyboard, preview and timeline of Tomorrow’s Ticket](assets/editor.jpg)](https://github.com/MaheshMakwanaOfficial/creator-video-skills/archive/refs/heads/main.zip)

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

## Install

With Node.js and the [Skills CLI](https://skills.sh/docs/cli), run the following in your project folder. The first command lists the 12 skills. The second adds one skill for Codex and Claude Code. Keep only the agent flags you need.

```sh
npx skills@1.11.0 add MaheshMakwanaOfficial/creator-video-skills --list
npx skills@1.11.0 add MaheshMakwanaOfficial/creator-video-skills --skill pov-story -a codex -a claude-code --copy
```

Try `$pov-story Write a 15-second mystery about a lost key. Include a Cutboard block.` In Claude Code, start with `/pov-story`. To select another skill, use its folder name from the list.

**Manual setup** works without Node.js. Copy the individual skill folders you want from `skills/` into your project. Keep each folder name and the `SKILL.md` inside it. If a folder already exists, compare the files before replacing it.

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

## FAQ

**What can I export?**
Cutboard exports silent WebM drafts in landscape, portrait or square on supported browsers. Keep the tab visible during recording. Download SRT captions, a CSV shot list or an editable TXT script. The TXT saves the words and timing. Keep a separate copy of imported images.

**Can I use this offline?**
Unzip the kit and open `index.html` for the gallery or `cutboard.html` for the editor. If your browser blocks local artwork during export, the built-in illustrations take its place. Use **+ Still** to include a local image in the export.

**Does one prompt recreate the finished films?**
The prompts produce a timed plan. The clips show where a finished production can go with animation, illustration, sound and editing. Cutboard lets you rehearse the timing before making that final cut. It requires no API key. Your agent may have its own costs.

**How do I contribute?**
[Share an example](https://github.com/MaheshMakwanaOfficial/creator-video-skills/issues) with the skill name, the result and one change you would make. Leave out private footage and personal data. Run `node tests/cutboard.test.cjs` to check timing and exports. The optional `tests/dashboard.py` suite uses Python and Playwright.

## Credits

Created by [Mahesh Makwana](https://github.com/MaheshMakwanaOfficial). The original project excerpts illustrate the skills. The family album scene comes from an illustrated history production. Historical and legal clips are editing examples. Check original records before relying on their contents.

[MIT](LICENSE) covers the code, skill instructions and new written examples. The existing video excerpts and source productions retain their respective rights. The editor includes GPT-generated illustrations.
