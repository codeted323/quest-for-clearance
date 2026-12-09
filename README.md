# Quest for Clearance: The Legend of the Rule of Two

A deliberately cheesy, early-1990s-style point-and-click adventure game that teaches high school **FIRST® Robotics Competition** students the key ideas of the **FIRST Youth Protection Program (YPP)**.

**▶ Play it:** https://codeted323.github.io/quest-for-clearance/
**▶ Play the original low-res "classic" version:** https://codeted323.github.io/quest-for-clearance/classic/

> **Not affiliated with FIRST.** This is an independent, volunteer-made training aid. It is not produced, reviewed or endorsed by *FIRST*®. *FIRST*® and *FIRST*® Robotics Competition are registered trademarks of For Inspiration and Recognition of Science and Technology. This game does **not** replace FIRST's official Youth Protection training, your team's rules, or your school's policies.

---

## What it is

You play a rookie on Team 9999, the Cheese Wizards, across five chapters:

| Chapter | Setting | What it covers |
|---|---|---|
| I. The Shop of Beginnings | Team shop | Observable & interruptible, two cleared adults, Code of Conduct, saying no to solo time and private rides |
| II. The Dungeon of Direct Messages | Online | Personal info, late-night and disappearing DMs, moving chats to private channels, secrecy and grooming warning signs, how to report |
| III. The Pits of Peer Pressure | Competition pits | Hazing, private images, Youth Protection vs. game-play complaints |
| IV. The Hotel of Midnight Peril | Team travel | Hotel safety, rideshares, staying with the group, students can't chaperone (even at 18), no substances, a friend in crisis |
| V. The Help Desk at the End of the World | Boss fight | No proof needed, no permission needed, no retaliation, patterns matter |

On a computer or a phone held sideways, the game runs Sierra-style: everything stays inside one 4:3 screen, and narration and choices pop up in a message window over the scene. On a phone held upright, the choices sit in a fixed panel under the scene so they're easy to read and tap. Text appears all at once, like the originals.

Players pick dialogue choices, earn points (out of 250), collect items, unlock a 17-entry **Rule Book**, and finish with a printable-looking certificate. Wrong answers get a goofy "Quest Stumble" screen. The serious moments (grooming warning signs, private images, a friend talking about self-harm) intentionally drop the jokes and give calm, accurate guidance instead.

## Saving progress

- The game **autosaves** after every scene and has **3 save slots**. Saves are stored in your browser (`localStorage`), so they stay on that device and browser only.
- To move a game to another device, use **Save → Copy code**, then **Restore → paste code** on the other device.
- Clearing browser data or using private/incognito mode will erase saves.

## Sources the content is based on

All rules in the game come from FIRST's public Youth Protection materials (Program Guide **updated August 2026**), paraphrased for students:

- [FIRST Youth Protection Program page](https://www.firstinspires.org/programs/youth-protection-program)
- [FIRST Youth Protection Program Guide (PDF)](https://www.firstinspires.org/hubfs/web/about/policy/FIRST-YPP-ProgramGuide.pdf)
- [Appendix: Examples of Prohibited Conduct and Boundary Violations](https://www.firstinspires.org/hubfs/web/resource/ypp/ypp-guide_examples-of-prohibited-conduct-and-boundary-violations.pdf)
- [Appendix: Best Practices for Online Communication Platforms and Digital Interaction](https://www.firstinspires.org/hubfs/web/resource/ypp/ypp-guice_best-practices-for-online-communication-platforms-and-digital-interaction.pdf)
- [Appendix: Team Travel and Overnight Activities](https://www.firstinspires.org/hubfs/web/resource/ypp/ypp-guice_team-travel-and-ovenight-activities.pdf)
- [Appendix: Safety Requirements for Team Activities](https://www.firstinspires.org/hubfs/web/resource/ypp/ypp-guide_safety-requirements-for-team-actvities.pdf)
- [FIRST reporting portal](https://www.firstinspires.org/report)

**Reporting contacts shown in the game** (verify on FIRST's site before relying on them): firstinspires.org/report · safety@firstinspires.org · (603) 206-2050. In an emergency, call 911. In the US, anyone can call or text **988** for mental health crisis support.

FIRST updates these documents. If a rule changes, the story text in `index.html` should be updated to match. Mentors should review the game before using it with a team.

## How it was made

- **Built by a volunteer FRC mentor with [Claude](https://claude.ai)** (Anthropic's AI assistant), which researched the FIRST documents, wrote the story and code, and processed the art.
- **Art** was generated with Google Gemini from prompts written for this project, then cut out, scaled and reduced to 256 colors at 320×240 to match the VGA era.
- **Style** is inspired by early-90s adventure games. All characters, story and art are original to this project; it is not affiliated with any game company.

## Project layout

```
index.html        The game (VGA art version): story, rules, scenes, saves. Plain HTML/CSS/JS, no build step.
assets/           Backgrounds (bg_*.png, 320x240) and character sprites (transparent PNGs).
classic/          The original version with code-drawn "Intellivision-grade" pixel art.
tools/prep.py     Script that turned the raw Gemini images into game assets (magenta key-out, scaling, 256 colors).
tools/stages.json Where each character stands in each scene (also embedded in index.html as ST).
```

The `classic` branch also holds the original version as its own `index.html`.

### Editing the story

Everything lives in `index.html`:

- `N` holds every scene: `t` is the text, `s` is who's speaking, `st` is which stage to show, and `c` is the choices (`p` = points, `bad` = the "stumble" feedback, `learn` = Rule Book entries unlocked).
- `RULES` holds the Rule Book text.
- `ST` says which background and characters each stage uses; `POSE` picks the rookie's pose for each scene.

### Running locally

Any static file server works, for example `python3 -m http.server` in this folder, then open http://localhost:8000. (Opening `index.html` directly from disk may block the images in some browsers.)

## Hosting on GitHub Pages

Settings → Pages → Build and deployment → Source: **Deploy from a branch** → Branch: **main**, folder **/ (root)** → Save. The site appears at `https://<username>.github.io/quest-for-clearance/` within a minute or two.
