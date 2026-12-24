# Meow — Human-to-Cat Communication Companion

MEOW is a browser-based prototype for a two-way human–cat interaction:
1. A person records a short phrase in their own familiar voice.
2. The site can play that recording with a small pitch-and-speed lift as an experimental cat-directed speech cue.
3. The person gives the cat space to respond and can record naturally occurring meows or other sounds.
4. The person adds body-language and situation notes to help interpret the response cautiously.

## Current MVP
- Responsive single-page web app.
- Records the human's message and the cat's response using the browser microphone.
- Replays the original human recording and offers a cat-directed playback option at a gentle pitch/speed lift.
- Lets the user choose a subtle playback adjustment; the original voice remains available.
- Shows playback controls so the preview can be paused or stopped.
- Saves and displays observation notes in a browser-session history, with a delete option.
- Provides an experimental, local-only summary of basic cat-recording signal level and texture.
- Keeps audio in the browser page; recordings are not uploaded to a server.
- Runs automated HTML structure and JavaScript syntax checks before GitHub Pages deployment.

## Important accuracy note
This is **not** a literal human-language-to-cat-language translator. There is no scientifically validated universal sound that means “come here” to every cat. Research indicates cats can recognise their names and can distinguish their owner's cat-directed speech from ordinary speech; studies also describe cat-directed speech as having a higher pitch. MEOW uses that evidence only as a cautious interaction idea: it keeps the owner's voice and offers a modest pitch/speed adjustment. Whether a particular cat responds depends on that cat and its learned associations. The site does not claim to know exactly what a meow means.

Research:
- [Domestic cats discriminate their names from other words — Scientific Reports (2019)](https://www.nature.com/articles/s41598-019-40616-4)
- [Discrimination of cat-directed speech from human-directed speech — Animal Cognition (2022)](https://pubmed.ncbi.nlm.nih.gov/36280656/)
- [How's my kitty? Acoustic parameters of cat-directed speech — Behavioural Processes (2022)](https://pubmed.ncbi.nlm.nih.gov/36191757/)

## Run
Open `index.html` from a local web server or use the deployed GitHub Pages site. The workflow in `.github/workflows/pages.yml` deploys the root site after pushes to `main`. Microphone access requires HTTPS or localhost and the user's permission.

## Roadmap
1. Add automated browser interaction tests and accessibility checks.
2. Design an opt-in, owner-consented recording workflow with clear deletion controls.
3. Build and evaluate a cat-vocalisation model using appropriately labelled recordings and held-out cats.
4. Present any model outputs as uncertain possibilities, not guaranteed translations.
5. Test playback settings with cat-welfare safeguards and independent review.

## Safety and privacy
- Keep playback quiet and brief. Do not repeatedly play sounds to force a response.
- Let cats approach or disengage freely; stop if they appear uncomfortable.
- Audio stays in the current page and is not uploaded by this prototype. Session notes are stored in browser session storage.
- Audio measurements are not emotion detection or veterinary advice.
