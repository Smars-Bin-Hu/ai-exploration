# AI Exploration

The finished products behind the company SharePoint folder "AI Exploration". Only finished things are kept here, plus the PowerPoint masters that are finished on the company computer: no build scripts. The videos, the course list and the masters are made in the private repository `copilot-harness-engineering`; the Guide's pages are written in the public [copilot-agentic-harness-guide](https://github.com/Smars-Bin-Hu/copilot-agentic-harness-guide), which publishes their PDFs.

## What is here

| Path | What it is | Where it comes from |
|---|---|---|
| `AI Exploration/0 MUST READ.pdf` | the one-page map of the folder. **Company computer only**, not in git | exported from `masters/0 MUST READ.pptx` |
| `AI Exploration/1 Showcase/` | `Why AI-assisted development has not taken off.pdf` (for a leader) and `Real Tasks/` (one folder per real task). **Company computer only**, not in git | exported from `masters/` |
| `AI Exploration/2 Ask the Harness Guide/Knowledge/pdf/` | the knowledge of the M365 Copilot agent that explains the harness: one PDF per page. Not in git | downloaded by `tools/get-guide.ps1` from the Releases of the public [Harness Guide](https://github.com/Smars-Bin-Hu/copilot-agentic-harness-guide) |
| `AI Exploration/3 Courses/` | videos, one topic each, in `Basic/`, `Advanced/`, `Harness tutorials/`, `Lessons/`, `Team updates/`; `Course list.pdf` | made elsewhere, committed here |
| `AI Exploration/4 Install the harness/` | the install guide, the install package, the knowledge base. **Company computer only**; zips and installers never leave it | exported from `masters/Install the harness.pptx` |
| `masters/` | the PowerPoint masters that are finished on the company computer: `0 MUST READ.pptx`, `Install the harness.pptx` (fill in the grey "[Company: …]" parts), `Why AI-assisted development has not taken off.pptx`, `Real Tasks template/` (the template and a sample with fake data). Edit in PowerPoint, export the PDF into the folder named above | committed here |
| `tools/` | `get-guide.ps1` and `publish.ps1`, for the company computer | |

## On the company computer

The company computer has a clone of this repository (public: no sign-in), and a folder that SharePoint syncs.

```powershell
git pull --ff-only
.\tools\get-guide.ps1               # preview: which Guide PDFs are new, changed or gone
.\tools\get-guide.ps1 -Apply        # download the newest Guide Release into 2 Ask the Harness Guide\Knowledge\pdf
.\tools\publish.ps1                 # preview: what would be copied to SharePoint and deleted there
.\tools\publish.ps1 -Apply          # publish
```

- If Windows says running scripts is disabled, run each one as `powershell -ExecutionPolicy Bypass -File .\tools\get-guide.ps1` (same for `publish.ps1`), or once `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
- Behind the company proxy the scripts use your Windows sign-in. If `get-guide.ps1` says GitHub refused (its hourly limit for computers not signed in), wait an hour or set `$env:GITHUB_TOKEN`.
- `get-guide.ps1` touches only `2 Ask the Harness Guide\Knowledge\pdf\`. `-Version 1.9.8` takes one version instead of the newest. It swaps the whole folder at once, so a PDF open in Acrobat stops it before anything changes.
- `publish.ps1` mirrors `2 Ask the Harness Guide/` and `3 Courses/` (the destination becomes identical; files only it has are deleted) and copies `0 MUST READ.pdf`, `1 Showcase/` and `4 Install the harness/` (nothing deleted; a file that is newer there is left alone). It refuses to run while the Guide PDF folder is empty, so a missing download never empties it on SharePoint. The first run asks for the synced folder and keeps it in `%USERPROFILE%\.ai-exploration-publish.json`.
- `-Apply` is needed for anything to change; deletions are asked about again. `-Mirror` also deletes, in the three company-only items, files that are no longer in the clone.
- A file open in PowerPoint or Acrobat cannot be copied: close it and run again. Do not run `git clean -x`: it deletes the company-only files.

**Once, the first pull after this change:** git stops tracking the Guide PDFs, so the pull deletes them from the clone. Run `.\tools\get-guide.ps1 -Apply` right after it, before `publish.ps1` (which refuses to run until the PDFs are there). At 1.9.8 the Guide has 25 PDFs: the older `…internals`, `01 Glossary` and `34 Version history` pages were merged into others, and `16 Write-back` is now `16 Write-back and git`. So the first `publish.ps1` after that lists those old PDFs for deletion on SharePoint: that is expected, answer yes.

Delete `_Archive/` in the SharePoint folder by hand once: the scripts never delete at the top level.
