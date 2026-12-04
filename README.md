# Russell LinkedIn Content Engine

**Retired 4 December 2026.** The daily GitHub Actions run ("Daily LinkedIn Content Pipeline") is disabled.

Why: Russell's LinkedIn posts now come from one weekly system, the Friday sweep (a Claude cloud scheduled task) plus the Post Animator in `~/Projects/Personal/linkedin-video/film`. The daily drafts from this engine had not reached him since mid November 2026 (the output Google Doc grew too large to write to) and were not being used.

The brief for the weekly system is `BRIEF.md` in the Google Drive folder "LinkedIn Content Engine".

To bring this engine back: `gh workflow enable "Daily LinkedIn Content Pipeline"`, and point `GOOGLE_DOC_ID` at a fresh Google Doc first.
