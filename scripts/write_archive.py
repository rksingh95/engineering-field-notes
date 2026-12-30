from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
for a in json.loads((ROOT/'scripts/articles.json').read_text()):
    d=f"2026-12-{a['day']:02d}"
    s=f"{d}-{a['slug']}"
    title=a['title']
    lines=[f"# {title}","",f"*{d} · {a['topic']} · Editorial archive*","",a['hook'],"","## Example","",a['example'],"",f"![Illustrative architecture: {title}](../../../exports/2026/12/{s}.png)","",f"[Editable draw.io diagram](../../../diagrams/2026/12/{s}.drawio) · [SVG vector](../../../exports/2026/12/{s}.svg)","","## Engineering principle",""]+[f"- {x}" for x in a['explain']]+["","## Validate it","",a['test'],"","## Key takeaway","",f"**{a['takeaway']}**","","## Further reading",""]+[f"- [{label}]({url})" for label,url in a['sources']]+["","*This example is illustrative; the article does not claim that a real production system was tested.*",""]
    (ROOT/f"articles/2026/12/{s}.md").write_text("\n".join(lines))
    # A concise share-ready companion, not an assertion of social publication.
    (ROOT/f"social/2026/12/{s}.md").write_text(f"# Social reference — {d}\n\nHistorical topic; actual social publication has not been independently verified.\n\n{a['hook']}\n\n**{a['takeaway']}**\n\nRead the article and editable architecture diagram:\nhttps://github.com/rksingh95/engineering-field-notes/blob/main/articles/2026/12/{s}.md\n")
