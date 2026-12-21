"""Generate the original mnemonic SVG icons for Chapter 1 related words.

Country flags and occupation illustrations are WebP crops from the supplied
textbook pages and are intentionally not recreated by this script. The related-
word strips have no source illustrations, so their icons are original artwork.
Run from the repository root with: python scripts/generate-chapter-one-illustrations.py
"""
from pathlib import Path

ROOT = Path("public/images/chapter-01")


def write(folder: str, filename: str, markup: str, viewbox: str = "0 0 256 256") -> None:
    title = filename.replace(".svg", "").replace("-", " ").title()
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-labelledby="title desc">
<title id="title">{title}</title><desc id="desc">Original Chapter 1 vocabulary illustration.</desc>
{markup}
</svg>'''
    target = ROOT / folder / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


related = {
    "eoneu-which.svg": ('#dcd5ff', '''<circle cx="128" cy="125" r="72" fill="#fff" stroke="#7466d7" stroke-width="8"/><path d="M112 103q3-27 29-27 28 0 28 25 0 17-21 30-16 10-16 25" fill="none" stroke="#7466d7" stroke-width="12" stroke-linecap="round"/><circle cx="132" cy="179" r="7" fill="#7466d7"/>'''),
    "saram-person.svg": ('#bde8d8', '''<circle cx="128" cy="92" r="42" fill="#ffd9b5" stroke="#51465e" stroke-width="6"/><path d="M57 216q4-78 71-78t71 78" fill="#8d7cf5" stroke="#51465e" stroke-width="7"/><path d="M108 91h3m34 0h3m-28 20q10 7 20 0" stroke="#51465e" stroke-width="5" stroke-linecap="round"/><path d="M91 64q9-28 38-28 27 0 37 27" fill="#57464e"/>'''),
    "ireum-name.svg": ('#ffe0ad', '''<path d="M62 53h106l33 34v118H62z" fill="#fff" stroke="#635672" stroke-width="8" stroke-linejoin="round"/><path d="M168 53v37h33" fill="#ffe8c6" stroke="#635672" stroke-width="7"/><circle cx="108" cy="132" r="23" fill="#b4a5ff"/><path d="M147 119h32m-32 27h32m-73 30h73" stroke="#8275ae" stroke-width="8" stroke-linecap="round"/>'''),
    "gukjeok-nationality.svg": ('#b8defc', '''<circle cx="128" cy="128" r="84" fill="#fff" stroke="#6c80c7" stroke-width="8"/><path d="M45 128h166M128 45q42 42 0 166M128 45q-42 42 0 166" fill="none" stroke="#6c80c7" stroke-width="6"/><path d="M64 84q64 30 128 0M64 172q64-30 128 0" fill="none" stroke="#6c80c7" stroke-width="6"/><path d="M179 68c-14-8-31-1-35 14-5 18 16 29 35 16 11-9 11-22 0-30z" fill="#ff9fbf"/>'''),
    "nugu-who.svg": ('#e8d9ff', '''<circle cx="128" cy="126" r="78" fill="#fff" stroke="#8674dd" stroke-width="8"/><circle cx="128" cy="92" r="25" fill="#ffd9b5"/><path d="M84 173q3-48 44-48t44 48" fill="#9a89ef"/><path d="M111 87q2-20 20-20 19 0 19 18 0 11-14 19-10 6-10 16" fill="none" stroke="#6151ae" stroke-width="8" stroke-linecap="round"/><circle cx="126" cy="136" r="5" fill="#6151ae"/>'''),
    "ssi-honorific.svg": ('#ffd1e2', '''<path d="M54 86q0-35 74-35t74 35v73q0 35-74 35t-74-35z" fill="#fff" stroke="#c66c95" stroke-width="8"/><path d="M92 115q3-19 20-19 18 0 18 18 0 11-13 18-9 5-9 14" fill="none" stroke="#c66c95" stroke-width="8" stroke-linecap="round"/><circle cx="109" cy="159" r="5" fill="#c66c95"/><path d="M152 110h27m-27 20h27m-27 20h19" stroke="#c66c95" stroke-width="6" stroke-linecap="round"/>'''),
    "jeo-i-humble.svg": ('#d3e9ff', '''<circle cx="128" cy="82" r="32" fill="#ffd9b5" stroke="#51465e" stroke-width="6"/><path d="M63 215q3-81 65-81t65 81" fill="#7297e2" stroke="#51465e" stroke-width="7"/><path d="M107 79h3m35 0h3m-27 18q10 7 20 0" stroke="#51465e" stroke-width="5" stroke-linecap="round"/><path d="M78 147q50 28 100 0" fill="none" stroke="#fff" stroke-width="7"/><path d="m105 155 23 20 23-20" fill="none" stroke="#fff" stroke-width="6"/>'''),
    "aniyo-no.svg": ('#ffd4b5', '''<circle cx="128" cy="128" r="80" fill="#fff" stroke="#df7d80" stroke-width="9"/><path d="m81 81 94 94m0-94-94 94" stroke="#e46c75" stroke-width="18" stroke-linecap="round"/>'''),
    "ne-yes.svg": ('#c5efde', '''<circle cx="128" cy="128" r="80" fill="#fff" stroke="#55ac8b" stroke-width="9"/><path d="m83 132 30 31 64-72" fill="none" stroke="#55ac8b" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'''),
}
for filename, (accent, art) in related.items():
    markup = f'''<rect width="256" height="256" rx="34" fill="#f8f6ff"/><circle cx="207" cy="49" r="27" fill="{accent}" opacity=".82"/><circle cx="48" cy="210" r="25" fill="{accent}" opacity=".4"/>{art}'''
    write("related", filename, markup)

print(f"Generated {len(related)} original related-word icons.")
