# Meow — Cat Communication Companion

A browser-based MVP for recording a person's gentle voice message, capturing a cat's response, and noting behavioural context.

## Current MVP
- Responsive single-page web app.
- Records voice and cat-response audio using the browser microphone.
- Lets the user replay recordings in the current page.
- Saves and displays observation notes in a visible browser-session history.
- Lets users delete saved notes during the current browser session.
- Provides an experimental, local-only summary of basic audio signal level and texture; it does not identify meow meaning.
- Keeps recorded audio local to the page; this prototype does not upload audio.
- Explains the scientific limitation: meows cannot currently be translated into exact human sentences.

## Run
Open `index.html` from a local web server or enable GitHub Pages with **GitHub Actions** as the Pages source. The workflow in `.github/workflows/pages.yml` deploys the root site after pushes to `main`. Microphone access generally requires HTTPS or localhost and user permission.

## Roadmap
1. Add automated browser tests and accessible recording-state feedback.
2. Collect owner-consented, labelled recordings before evaluating any machine-learning classifier.
3. Test candidate models against held-out cats and publish measured limitations.
2. Build an opt-in dataset workflow with careful labelling and owner consent.
3. Evaluate cat-vocalisation and context models on validated data.
4. Present model outputs as uncertain possibilities, never guaranteed translations.
5. Add accessible mobile layouts and optional language support.

## Safety and accuracy
Do not play loud or repeated sounds to provoke a response. Let cats approach or disengage freely. Audio classification is not a substitute for veterinary advice, and this app does not claim to read a cat's thoughts.
