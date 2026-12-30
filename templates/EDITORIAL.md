# Editorial and visual standards

## Each daily edition

1. Research up to five consequential, fresh developments. Prefer original announcements, release notes, research and official documentation. Distinguish secondary reporting and avoid repetitions.
2. Archive the complete verified briefing in `briefings/YYYY/MM/YYYY-MM-DD.md`.
3. Select one topic matching the engineering audience, then write a standalone, readable Markdown article (typically 200–400 words) in `articles/YYYY/MM/YYYY-MM-DD-slug.md`: hook, concrete example, technical explanation, tradeoffs, practical action, takeaway and original sources.
4. Create an editable native draw.io diagram in `diagrams/YYYY/MM/YYYY-MM-DD-slug.drawio`. Choose the appropriate modeling approach for the domain (e.g. C4, UML sequence/state, BPMN, DFD, security trust boundary or infrastructure topology). Avoid forcing all topics into the same flowchart.
5. Export the diagram to SVG and, when possible, 1920 × 1080 PNG in `exports/YYYY/MM/`, embed it using a relative Markdown image path, and provide a separate editable source link. Keep source and export consistent. Validate graph topology, arrows, labels and outcomes; inspect the export at full size and mobile scale.
6. Write a separate social draft in `social/YYYY/MM/YYYY-MM-DD-slug.md` including the article's verified public GitHub URL. Present LinkedIn, Threads and X formats separately. LinkedIn publication requires the user's approval and authorized scheduling access; do not claim a post was published based on a draft.
7. Update the README article index. Verify links, confirm the commit, and return the actual article URL. If a date/slug already exists, do not overwrite or duplicate it without checking the existing edition.
 
## Visual identity

- White 16:9 canvas, legible sans serif, restrained neutral blue and grey, green allowed/success and red blocked/failure.
- Use concise explanations and meaningful connector labels. Red denial paths terminate; no ambiguous crossing or bypass.
- Make the core idea understandable in five seconds without crowding the architecture.
- Include a clear **Key takeaway** footer.
- Use deterministic native/vector rendering instead of generative images for technical diagrams.

## Evidence and privacy

No invented figures, unverifiable product-release claims or fabricated implementation experience. Label illustrative architecture and application-level recommendations. Separate documentation-backed capabilities from design choices. Do not copy articles; summarize them and link to their original source. Never commit credentials, private employer details, personal information or protected assets.

Use the actual briefing date for the briefing and the intended social-post date for the article when preparing tomorrow’s edition. Do not represent an editorial date as a verified social publication date.
