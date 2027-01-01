# Defense slides

    npm run dev       # edit: slides.md reloads as you save
    npm run build     # finished copy in dist/
    npm run serve     # show the finished copy (works offline)
    npm run export    # defense.pdf, one page per click (needs build + serve running)
    npm run pptx      # defense.pptx, one slide per click (needs build + serve running)

Presenter view with notes and timer: http://localhost:3030/presenter

| Change | Where |
|---|---|
| Text, order | `slides.md` |
| What you say | `NOTES.md` |
| Colours, font sizes | `style.css`, and `anim/common.py` for the videos |
| Result plots | `components/ModelBars.vue`, `components/Ladder.vue`, `components/DotPlot.vue` (numbers: `anim/plot_data.py`) |
| Notation comparison | `components/Notations.vue` |
| Atom matching | `components/AtomMap.vue` |
| Animation speed | `SPEED` in `components/ClipPlayer.vue` |
| Animations | `anim/story.py`, `anim/algorithms.py` |

Render one animation: `cd anim && ./render.sh Hungarian` (Git Bash; `Q=l` in front for a quick preview).
Each `self.cue()` in a scene is one click on the slide.

Test everything: `npm run build`, `npm run serve`, then `node check.mjs`.
