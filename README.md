# BULERGO Content Engine

**Skill author:** 子正 · Fearless Zi  
**Brand:** Bulergo  
**Skill path:** `.agents/skills/bulergo-content-engine/SKILL.md`

A Codex skill for researching, planning, producing, checking and preparing knowledge-led Xiaohongshu posts for Bulergo.

## Install

1. Unzip this repository package.
2. Copy the `.agents/` directory into the root of your GitHub repository (merge with an existing `.agents/` directory; do not overwrite unrelated skills).
3. Copy the remaining `config/`, `database/`, `knowledge/`, `scripts/`, `templates/`, `assets/` and `output/` directories into the same repository root.
4. Replace the two placeholder brand PNGs in `assets/brand/` with your official Bulergo assets, keeping the filenames:
   - `bulergo-b.png`
   - `bulergo-w.png`
5. Commit and push.

Codex should discover the skill at `.agents/skills/bulergo-content-engine/SKILL.md`. In a Codex task, invoke it by asking for the Bulergo Content Engine skill, or ask Codex to use the skill for a specific task.

## Example requests

- “Use the Bulergo Content Engine. Research current trends and propose five non-duplicate topics.”
- “Use the Bulergo Content Engine to research and produce one two-image post about [topic].”
- “Resume task [task_id] and finish QA.”
- “Prepare this approved post in the Xiaohongshu creator interface. Do not publish until I confirm the exact final preview.”
- “Record these post metrics and update the editorial learning log.”

## Folder map

- `.agents/skills/.../SKILL.md` — operating instructions.
- `config/` — brand, editorial, platform and scoring settings.
- `database/` — durable topic exclusions, backlog, trends and publishing history.
- `knowledge/` — curated technical notes and source ledger.
- `scripts/` — local validation and similarity screening helpers.
- `templates/` — reusable editorial task templates.
- `assets/brand/` — replaceable logo placeholders.
- `output/` — drafts, approved deliverables and reports.

## Important operating notes

- The skill does not automate social interactions. It may prepare a post and, with explicit per-post approval, submit it through the normal authenticated creator interface if the Codex environment has supported browser automation.
- Do not bypass platform security, access controls, or AI-content disclosure requirements.
- Browser publishing support depends on the Codex environment and available approved tools. If unavailable, the skill prepares a ready-to-upload package.
- Keep the topic database under version control so deduplication survives across sessions and machines.
- Trend research must record source and retrieval time. If live trend data is inaccessible, the skill must disclose the limitation.
