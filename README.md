# MEOW — Experimental Human-to-Cat Communication Research Prototype

MEOW lets a person speak or type a short message in a supported language, estimates a broad intention, and plays a short, quiet, synthetic cat-like sound cue.

## Current prototype
- Text input in any language the user can type.
- Optional browser speech recognition with standard presets and a custom BCP-47 language code (availability still depends on browser support).
- Simple phrase matching for greeting, come/attention, food, play, affection, and give-space intentions, including common English and Tamil phrases.
- Manual intention selection when automatic detection is uncertain.
- Locally generated synthetic chirp/meow-like tones using Web Audio; no external audio files or server upload.
- Cat response recording and cautious context guide.
- Basic acoustic measurements only; not AI emotion recognition or translation.
- Session notes stored in browser session storage.

## Scientific limitation
There is no scientifically validated universal cat language or word-for-word human-to-cat translator. The sounds generated here are **synthetic experimental cues**, not authentic cat speech and not sounds proven to communicate the selected intention. Cats interpret sounds in context and vary individually. A cat may ignore a cue or respond differently.

## Welfare and privacy
- Keep volume low and playback brief. Try a cue once, then wait.
- Never use repeated playback to force a response. Let the cat approach or leave freely.
- For “give space,” MEOW deliberately plays no sound.
- Browser speech recognition may use the browser's speech service; check browser privacy settings. Typed text and generated tones are processed locally by this page.
- Cat recordings stay in the page and are not uploaded. Session notes use session storage.
- This is not veterinary advice.

## Research background
- [Cats discriminate their names from other words — Scientific Reports (2019)](https://www.nature.com/articles/s41598-019-40616-4)
- [Cats distinguish cat-directed from human-directed speech — Animal Cognition (2022)](https://pubmed.ncbi.nlm.nih.gov/36280656/)
- [Acoustic parameters of cat-directed speech — Behavioural Processes (2022)](https://pubmed.ncbi.nlm.nih.gov/36191757/)

## Experimental audio classifier baseline

A consent-first training/evaluation scaffold is in `ml/`. It classifies broad *vocalization types* (for example, meow/purr/trill/hiss) from WAV recordings; it does not infer emotions or translate meanings. It requires a real, labelled dataset with multiple anonymous cats and performs a group split by cat to reduce leakage. No model is bundled or trained because the repository currently has no consented recordings. See [ML setup](ml/README.md).

## Research roadmap and data schema

See [the AI research plan](docs/AI_RESEARCH_PLAN.md) for the target architecture, milestones, evaluation gates, and animal-welfare requirements. The [data folder](data/README.md) contains a metadata-only CSV template; it contains no real recordings or trained model. Do not commit private animal audio or personal information.

## Run and deploy
Open `index.html` from HTTPS or localhost. GitHub Actions runs `python3 tests/check_site.py` and deploys the root folder to GitHub Pages.


## Run MEOW locally with OpenRouter

The recommended mode is a local-only FastAPI server. The UI and API are served from `http://127.0.0.1:8765`; the backend binds to loopback and is not exposed to your network.

1. Install Python 3.10 or newer.
2. Run `run_local.ps1` from PowerShell. It creates a virtual environment and installs dependencies.
3. On first run, Notepad opens `.env`. Paste your OpenRouter key after `OPENROUTER_API_KEY=`, save, and close Notepad. Never share or commit this file.
4. Open `http://127.0.0.1:8765`. Use **Understand with OpenRouter AI** for multilingual broad-intent estimation. Manual selection and the browser-local cue generator remain available.
5. Stop the server with Ctrl+C in its terminal.

The default model is `openrouter/free`; change `OPENROUTER_MODEL` in your local `.env` to another text model slug if desired. Availability, rate limits, and pricing depend on the selected model and account. Set a low usage limit on your API key. Only the human message text is sent to OpenRouter; cat recordings are not sent.

OpenRouter is an external AI service, so message text leaves your PC for inference. The API key stays in the local backend environment and is never sent to the browser. GitHub Pages is a static preview and cannot host this private-key backend.
