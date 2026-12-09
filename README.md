# Emirates Realty Group website

Updated 9 Dec 2026: added Equinox Residences AlMarkaz ADGM to `data/projects.json` and a standalone landing page at `/equinox-almarkaz/`.

Static site (no build step). Deploy the whole folder to Vercel, Netlify or any static host.

- Brand colours: `assets/css/site.css` (:root at the top).
- Menu, WhatsApp number and messages, lead-form endpoint, footer: `data/site.json`.
- Projects: `data/projects.json` · Guides: `data/guides.json` · FAQ: `data/faq.json` · Glossary: `data/glossary.json` · Tools shown: `data/tools.json`.
- Pages are generated from `build.py` (shared header/footer template). Edit there and run `python3 build.py`, or edit the .html files directly.

Before going live:
1. `data/site.json` → `whatsapp.number` is still the Speakvest number. Replace it with ERG's WhatsApp number.
2. `data/site.json` → `formEndpoint` still points at the Speakvest Google Sheet. Every lead carries `"brand": "Emirates Realty Group"`, but you may want ERG's own sheet or CRM.
3. Social links (Instagram, Facebook, Threads) and the domain emiratesrealtygroup.com are set.
