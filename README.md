# AI Exploration

The finished products behind the company SharePoint folder "AI Exploration". Only finished things are kept here, plus the PowerPoint masters that are finished on the company computer: no build scripts. The videos, the install template and the masters are made in the private repository `copilot-harness-engineering`; the Guide's pages are written in the public [copilot-agentic-harness-guide](https://github.com/Smars-Bin-Hu/copilot-agentic-harness-guide), which publishes their PDFs.

## What is here

Three parts are public and kept here: the courses, the Guide's PDFs and the install guide. The company computer adds `0 MUST READ.pdf` and `4 Showcase/`, which are never in git.

| Path | What it is | Where it comes from |
|---|---|---|
| `AI Exploration/1 Courses/` | videos, one topic each, in `Basic/`, `Advanced/`, `Lessons/`, `Mindset/`, named `<nn> - <title>.mp4`, each under GitHub's 100 MB limit. No course list: a series fills in as videos come out | made in the private repository, committed here |
| `AI Exploration/2 Ask the Harness Guide/Knowledge/pdf/` | the knowledge of the M365 Copilot agent that explains the harness: one PDF per page. Not in git. Keep the folder name: the agent on SharePoint reads this path | downloaded by `tools/get-guide.ps1` from the Releases of the public [Harness Guide](https://github.com/Smars-Bin-Hu/copilot-agentic-harness-guide) |
| `AI Exploration/3 Install the harness/` | `Install the harness.pptx`: the public install guide, a template: the drawings of Windows marked "replace with a screenshot" are listed on its last page. Everything else in this folder is **company computer only** and git-ignored: the filled-in company copy and its PDF, the install package (zip), `programs/` | the template is made in the private repository, committed here |
| `AI Exploration/0 MUST READ.pdf` | the one-page map of the folder. **Company computer only** | exported from `masters/0 MUST READ.pptx` |
| `AI Exploration/4 Showcase/` | `Why AI-assisted development has not taken off.pdf` (for a leader) and `Real Tasks/` (one folder per real task). **Company computer only**, kept there | exported from `masters/` |
| `masters/` | the PowerPoint masters of the company-only items: `0 MUST READ.pptx`, `Why AI-assisted development has not taken off.pptx`, `Real Tasks template/` (the template and a sample with fake data). Edit in PowerPoint, export the PDF into the folder named above | committed here |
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
- `publish.ps1` mirrors `1 Courses/` and `2 Ask the Harness Guide/` (the destination becomes identical; files only it has are deleted) and copies `0 MUST READ.pdf`, `3 Install the harness/` and `4 Showcase/` (nothing deleted; a file that is newer there is left alone). It refuses to run while the Guide PDF folder is empty, so a missing download never empties it on SharePoint. The first run asks for the synced folder and keeps it in `%USERPROFILE%\.ai-exploration-publish.json`.
- `-Apply` is needed for anything to change; deletions are asked about again. `-Mirror` also deletes, in `3 Install the harness/` and `4 Showcase/`, files that are no longer in the clone.
- The install guide: do not edit `Install the harness.pptx` itself (a changed tracked file stops `git pull`). Save a copy as `Install the harness - company.pptx` in the same folder, replace the drawings with screenshots there (the last page lists them; then delete that page), and export its PDF next to it. Git ignores both.
- A file open in PowerPoint or Acrobat cannot be copied: close it and run again. Do not run `git clean -x`: it deletes the company-only files.

**Once, the first pull after the folders were renumbered (2026-12):** the pull moves `3 Courses/` to `1 Courses/` and deletes `Team updates/` and `Harness tutorials/`, and takes `Install the harness.pptx` out of `masters/`. By hand, in the clone (git does not touch these, they are not in it): rename `1 Showcase` to `4 Showcase`, and move what is in `4 Install the harness` into `3 Install the harness` (the pull made that folder for the template), then delete the empty `4 Install the harness`. In the SharePoint folder: delete `1 Showcase`, `3 Courses` and `4 Install the harness` once the new folders are there, since the scripts never delete at the top level. `0 MUST READ.pdf` still shows the old names until it is rebuilt.

**Once, the first pull after the Guide PDFs left git:** git stops tracking the Guide PDFs, so the pull deletes them from the clone. Run `.\tools\get-guide.ps1 -Apply` right after it, before `publish.ps1` (which refuses to run until the PDFs are there). At 1.9.8 the Guide has 25 PDFs: the older `…internals`, `01 Glossary` and `34 Version history` pages were merged into others, and `16 Write-back` is now `16 Write-back and git`. So the first `publish.ps1` after that lists those old PDFs for deletion on SharePoint: that is expected, answer yes.

Delete `_Archive/` in the SharePoint folder by hand once: the scripts never delete at the top level.
