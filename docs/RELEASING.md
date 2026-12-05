# How ShipReady ships

ShipReady is built the way product teams work: **one feature a day, one release a week, a public roadmap.**
Everything below takes about 15 minutes a day once it's a habit.

## The daily loop (one feature = one issue = one pull request)

1. **Pick today's issue.** It's on the [current milestone](https://github.com/aiwithsubh/shipready/milestones)
   and on today's card on the [roadmap site](https://aiwithsubh.github.io/ai-career-os/45/). Assign it to yourself.
2. **Branch.**
   ```bash
   git switch main && git pull && git switch -c feat/f04-gemini-provider
   ```
3. **Build it with a test.** Its "Done when" checklist in the issue is your definition of done.
4. **Check locally.**
   ```bash
   uv run ruff check . && uv run pytest -q
   ```
5. **Add one line to `CHANGELOG.md`** under `[Unreleased]` → `Added` / `Changed` / `Fixed`.
6. **Open a pull request** whose description says `Closes #<issue number>`.
   ```bash
   gh pr create --fill
   ```
7. **Merge when CI is green.** The issue closes itself, and the Roadmap workflow moves it to "Shipped"
   in [ROADMAP.md](../ROADMAP.md) and on the roadmap site.

**What counts as shipping:** a real change someone could use or verify: a feature, a test that proves
something, an eval case, a bug fix. Not README tweaks to keep a streak alive. Reviewers can tell.

**Not finished by the end of the day?** Merge what works behind a clear name (for example "F09 part 1:
retrieval threshold"), leave the issue open, and finish it on Sunday's buffer time. Don't merge broken code.

## The weekly release (Sundays)

1. Make sure every issue in the week's milestone is closed, or move unfinished ones to the next milestone
   (this is normal; real teams do it too).
2. In `CHANGELOG.md`, rename `[Unreleased]` to `[0.X.0] - YYYY-MM-DD` and add a new empty `[Unreleased]`.
3. Bump the version in `pyproject.toml` and `src/shipready/__init__.py`, then commit:
   `chore: release v0.X.0`.
4. Tag and publish the release (GitHub writes the list of merged PRs for you):
   ```bash
   git tag v0.X.0 && git push origin v0.X.0
   ```

   ```bash
   gh release create v0.X.0 --title "v0.X.0: <theme>" --generate-notes
   ```
5. Edit the release on GitHub: paste the template below at the top and attach the demo.
6. Close the milestone. Post the release on LinkedIn with the demo and the live link.

### Release notes template

```markdown
## v0.X.0: <theme in a few words>

**What you can do now:** <one sentence a non-engineer understands>

**Demo:** <60-second video or GIF> · **Try it:** <live URL>

### Highlights
- <feature>: <what it does, and the number that proves it, e.g. "hit@5 = 0.85 on 20 golden questions">

### Built because of feedback
- <change> (requested in #<issue> by a user)

### Known limits
- <what doesn't work yet, honestly>

### Next
- <the next milestone's theme>: see ROADMAP.md
```

## Getting real users (from v0.2.0)

From the first public release, ask 3–5 developers to try the live demo and open an issue with the
**User feedback** template. Feedback issues get the `user-feedback` label; the best ones move into the
next milestone, and the release notes credit them under "Built because of feedback".
