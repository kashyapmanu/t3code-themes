# T3 Code themes

All my themes for [T3 Code](https://github.com/pingdotgg/t3code) in one place. Each one has a light and a dark mode.

![Kasumi Grid background in light and dark](hanami/kasumi-grid-preview.png)

| Theme | File | What it looks like |
| --- | --- | --- |
| **Linear Light · Classic** | [Theme](linear-light/linear-light.json) · [Design options](linear-light/mockup.html) | White canvas, cool grey sidebar, indigo actions and the compact Coach Blocks composer. |
| **Kasumi Grid** | [`hanami/kasumi-grid.json`](hanami/kasumi-grid.json) | Hanami Kasumi with small animated grids in the side margins and pink and violet light behind them |
| **Chai · Connecting People** | [Theme](chai/chai.json) · [Wallpaper](chai/chai.png) | Two steaming glasses frame a continuous reading column. The sunset fades in split view. Includes a compact composer. |
| **Coach Blocks** | [`coach/coach-blocks.json`](coach/coach-blocks.json) | Coach with solid rounded blocks in two corners and calmer colours: grey controls, blue messages and Send, orange for live work, yellow warnings ([preview](coach/coach-blocks-preview.png)) |
| **Coach** | [`coach/coach.json`](coach/coach.json) | Kasumi Grid in blue and orange: blue is the main colour, orange marks what is happening now ([preview](coach/coach-preview.png)) |
| **Hanami Kasumi** | [`hanami/hanami-kasumi.json`](hanami/hanami-kasumi.json) | Pink, with animated cherry blossoms, a compact chat box and higher-contrast switches |
| **Hanami Yozakura** | [`hanami/hanami-yozakura.json`](hanami/hanami-yozakura.json) | Hanami with calmer motion and a softer glow |
| **Hanami** | [`hanami/hanami.json`](hanami/hanami.json) | Pink, with falling petals and a compact chat box |
| **Lamplight Reader** | [`lamplight-reader/lamplight-reader.json`](lamplight-reader/lamplight-reader.json) | Low glare, serif chat text, made for long reading |
| **Ember Reader 2** | [`ember/ember-reader-2.json`](ember/ember-reader-2.json) | Warm orange, near-white page, 17px serif text |
| **Ember Reader** | [`ember/ember-reader.json`](ember/ember-reader.json) | Warm orange, 19px serif text |
| **Ember Compact** | [`ember/ember-compact.json`](ember/ember-compact.json) | The first Ember version, 19px serif text |
| **Claude** | [`claude/claude.json`](claude/claude.json) | Cream or charcoal with a terracotta accent and serif text |
| **Whirl** | [`whirl/whirl.json`](whirl/whirl.json) | Black, white and grey with a compact chat box |

## Install

Clone this repository, then run this from its folder with the theme you want:

```sh
~/.t3/bin/t3 theme set hanami/kasumi-grid.json
```

That adds the theme and switches to it.

For Chai, copy the wallpaper alongside the installed theme so T3 Code can find it. On macOS with the default themes folder, run

```sh
mkdir -p ~/.t3/userdata/themes
cp chai/chai.png ~/.t3/userdata/themes/
~/.t3/bin/t3 theme set chai/chai.json
```

## Changing Kasumi Grid

`hanami/make_kasumi_grid.py` builds Kasumi Grid from Hanami Kasumi. Square size, grid shape, light strength and colors are set at the top of the file.

```sh
python3 hanami/make_kasumi_grid.py hanami/kasumi-grid.json
```

## Credits and license

MIT. Everything in `hanami/` and `coach/` is based on **Somnus · Hanami** by [mako-code](https://github.com/mako-code/t3code-themes) and keeps that project's [license](hanami/LICENSE). Chai adapts the compact composer from Hanami under the same [license](hanami/LICENSE). The rest is under [`LICENSE`](LICENSE).
