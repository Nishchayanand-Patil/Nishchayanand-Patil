# Pixel Profile V3 — installation and troubleshooting

## A. GitHub (required for your public profile)

1. Extract this archive with WinRAR or Windows Explorer. Open the extracted folder containing README.md, assets/, and .github/. Turn on View > Show > Hidden items in Windows Explorer if needed.
2. Recommended: use GitHub Desktop to clone `https://github.com/Nishchayanand-Patil/Nishchayanand-Patil` to your computer. Copy the supplied README.md, assets/ and .github/ into the cloned repository root (replace matching files; do NOT replace its .git folder). Optional: keep index.html, .replit and SETUP.md locally or in Replit only. Do not upload the ZIP itself or add an enclosing folder.
3. In GitHub Desktop review the Changes tab, commit to main, and Push origin. GitHub's browser uploader can miss hidden folders: if uploading through the browser, upload assets and README and manually create `.github/workflows/snake.yml` and `.github/scripts/profile_cards.py` using Add file > Create new file, copying the exact contents from the archive.
4. On GitHub, verify that both .github files exist on the default branch. Settings > Actions > General: allow GitHub Actions and the listed actions. This workflow requests contents: write; organization policy or branch rules must permit its push. No PAT is needed. Do not add tokens to the repository.
5. Actions > Refresh pixel profile > Run workflow > main > Run workflow. It should generate GitHub API statistics and the snake, and commit the files to assets/. If it fails, expand the red step and inspect its log. No output branch is used by this version.
6. Refresh your GitHub profile. GitHub settings > Accessibility > Motion > Autoplay animated images > Enabled if you want looping GIFs. Open assets/pixel-header.gif, pixel-research.gif, pixel-quotes.gif directly to test. The contribution snake is a clearly labeled static initialization image before the first successful run. It becomes animated afterward. The daily workflow refreshes stats and snake.

## B. Replit or local browser (optional preview only)

Import/copy the extracted files (README.md, index.html, .replit and assets/) at the root of a Python-capable Replit app. Do not nest them one level deeper. Run this in the shell:

```sh
python3 -m http.server 8000 --bind 0.0.0.0
```

Use port 8000 in Preview. The included .replit contains the same command. Open `/index.html` or `/` in the preview. This is a static site: it loads all images from its own assets directory and uses no external widget service, frontend package, CDN, or API key. The HTML is a snapshot of this README and not automatically regenerated if you later edit README.md. After running Actions on GitHub, sync the updated assets to Replit. GitHub Actions does not run inside Replit.

For local Windows, simply open index.html in a browser after extraction or run `py -m http.server 8000` in the extracted folder and open http://localhost:8000. No Python packages are needed to preview. If Replit itself shows HTTP 402, verify the server in Shell and the Ports panel. If the local browser works but Replit still gives 402, the Replit preview/proxy or account service needs investigation; this package cannot bypass a platform billing/access restriction. GitHub does not need Replit or a deployment subscription.

## C. Checks

- A broken image icon usually means its path is wrong, its asset was not committed, or a remote image failed. Every README image in this version is local to the repository, and filenames are case sensitive.
- A visible GIF that does not move: open the file directly and check motion settings. The included header, status, research and quotes are looping GIFs. The snake is not animated until Actions succeeds.
- If the workflow is absent from Actions, create the two .github files on the default branch. If the push fails with permission denied, check repo policy and default branch protection; do not disable security protections indiscriminately.
- If a generator fails, the workflow keeps prior assets for that generator and reports the failed step. A race with another push may require rerunning. The live run is not tested from this archive.

## Information and privacy

All personal and career text from V2 is unchanged, including both original project spellings. The trophy panel represents real GitHub milestone counts, not third-party trophy ranks. The external profile view counter remains omitted because GitHub does not expose a native public view metric. The stats describe data accessible to the default GitHub Actions token; language data is from public non-fork repositories and the top ten languages reported per repo. The public profile assets and workflow are publicly accessible. No font files, credentials, or private API tokens are included.
