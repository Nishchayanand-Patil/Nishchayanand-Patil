# Pixel profile — installation

1. Open your public profile repository: https://github.com/Nishchayanand-Patil/Nishchayanand-Patil . If it does not exist, create a public repo named exactly `Nishchayanand-Patil`.
2. Extract this ZIP. Copy `README.md`, `assets/` and `.github/workflows/snake.yml` into the root of that repository. Preserve the folder structure. Replace the old README; don't replace other unrelated repository files. Commit to your default branch. `SETUP.md` is only a guide, not required.
3. Open **Actions → Generate pixel contribution snake → Run workflow**. On completion, an `output` branch containing your own two SVGs will be created. If Actions or write permissions are disabled, enable Actions and allow the workflow's `contents: write` permission under repository Settings → Actions → General (subject to account/organization policy).
4. Refresh https://github.com/Nishchayanand-Patil . The snake is regenerated daily when scheduled workflows are enabled. Until the first successful workflow run, its image URL will not resolve.

## Included
- `README.md`: complete GitHub profile, in GitHub-flavored Markdown.
- `assets/pixel-header.gif`: custom looping pixel-art terminal and workstation, with a static name and subtle motion.
- `assets/pixel-header.png`: static alternative; change the header filename in README to use it.
- `assets/pixel-footer.png`: matching terminal footer.
- `.github/workflows/snake.yml`: animated contribution snake for your account, in light and dark modes.

## Notes
- All original factual information, self-reported scores, contact links, three experiences, achievements and quotes are retained. Layout, wording capitalization, colors, and spacing were changed. The original names `SentraScope` and `SENTROSCOPE` differ; both spellings were intentionally retained pending your confirmation.
- The original contribution snake referenced Platane's account. This package instead uses your own account. The original SQL skill icon identifier is not used; SQL is retained as text.
- The header/footer are local assets. Typing, badges, icons, stats, streak, graph and trophies are third-party services. They may be rate-limited or unavailable, and the public stats service cannot guarantee private-commit reporting. No live deployment or workflow execution was performed here. No fabricated contribution metrics have been added.
- Design inspiration: https://github.com/mdazfar2/Cool-GIFs-For-GitHub/blob/main/README.md . The pixel header/footer are original assets; no third-party GIF was copied.
- Snake project: https://github.com/Platane/snk . Stats project: https://github.com/anuraghazra/github-readme-stats .
