# Sound effect sources

Every recording in `assets/sfx/` is cut from a CC0 (public domain) pack on OpenGameArt.
No credit is required; it is listed here so the packs can be found again.

| Pack | Author | Page |
|---|---|---|
| Interface Sounds | Kenney | https://opengameart.org/content/interface-sounds |
| 50 RPG sound effects | Kenney | https://opengameart.org/content/50-rpg-sound-effects |
| 54 Casino sound effects | Kenney | https://opengameart.org/content/54-casino-sound-effects-cards-dice-chips |
| 85 Short music jingles | Kenney | https://opengameart.org/content/85-short-music-jingles |
| 75 CC0 breaking / falling / hit sfx | rubberduck | https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx |
| Sound Effects Pack | Owlish Media | https://opengameart.org/content/sound-effects-pack |
| Swishes Sound Pack | | https://opengameart.org/content/swishes-sound-pack |
| 7 Eating Crunches | | https://opengameart.org/content/7-eating-crunches |
| Crunchy bite | | https://opengameart.org/content/crunchy-bite |
| Level up, power up, coin get (13 sounds) | | https://opengameart.org/content/level-up-power-up-coin-get-13-sounds |
| Horror SFX | | https://opengameart.org/content/horror-sfx |
| Oldschool win and die sounds | | https://opengameart.org/content/oldschool-win-and-die-jump-and-run-sounds |
| Heartbeat sounds | bart | https://opengameart.org/content/heartbeat-sounds |
| Fridge loop 1 | | https://opengameart.org/content/fridge-loop-1 |
| Air whoosh | | https://opengameart.org/content/air-whoosh |
| Short alarm | | https://opengameart.org/content/short-alarm |
| 5 break / crunch impacts | | https://opengameart.org/content/5-break-crunch-impacts |

## Rebuilding

1. Download the packs above and unpack them into one folder (single-file downloads can sit loose in it).
2. `python3 tools/sfx/build.py cut <that folder>` cuts every entry of `recipe.py` into `assets/sfx/`.
3. `python3 tools/sfx/build.py embed` puts `assets/sfx/*.mp3` into `pino.html` (the `const SFX_PACK=` line).

To swap a sound, change its line in `recipe.py` and run both steps. A key left out of `recipe.py`
keeps the game's synthesised sound.
