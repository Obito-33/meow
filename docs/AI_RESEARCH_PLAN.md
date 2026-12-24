# MEOW AI research and implementation plan

## Product target

Human microphone speech or typed text -> speech transcription -> intent/context understanding -> a newly generated cat-like audio cue -> speaker playback -> optional observation of the cat's voluntary response.

The output must be a separate synthesized sound, not the human recording with its pitch shifted.

## What exists today

- Browser speech recognition (browser-dependent) and typed text.
- Rule-based phrase matching for a small set of broad intents.
- Browser-local synthetic tones for selected intents.
- Cat response recording and basic acoustic measurements.
- A context guide based on user-observed sound, posture, and situation.

This is a prototype. The phrase matcher is not a trained AI model. The synthetic tones are not authentic cat speech and have not been shown to communicate the chosen intent to cats.

## Architecture to build

1. **Speech input:** retain typed input as a fallback; add robust multilingual speech-to-text with a visible transcript and correction step.
2. **Intent model:** replace phrase matching with a tested multilingual intent classifier. It must support an uncertainty/unknown result and must not infer more than the evidence supports.
3. **Cue research:** build a sound library only from properly licensed or consented recordings and published research. Study acoustic features and context; do not label sounds with assumed human sentence meanings.
4. **Cue generator:** generate short, low-volume, controllable audio patterns. Keep the output separate from the user's voice. Include a no-cue option.
5. **Cat response capture:** record only when the owner chooses; collect the cue context and voluntary response observation. Do not automatically replay or prompt repeated exposure.
6. **Evaluation:** test across multiple cats, homes, microphones, and contexts. Compare against a no-cue/control condition and measure observable responses using a predefined protocol. Keep a held-out test set.
7. **Release gates:** publish accuracy, uncertainty, limitations, and welfare findings. Do not call it a cat-language translator unless independent evidence supports that claim.

## Data requirements

A useful dataset needs many individual cats, repeated observations, diverse environments, and reliable labels. Each sample should include:
- anonymous cat code (not owner name or address)
- recording consent and source/license status
- recording context and observable body language
- audio file reference, duration, sample rate, and recording conditions
- annotator labels with confidence and disagreement retained
- whether a cue was played, cue version, and what happened afterwards

Do not infer a cat's exact intention from a meow alone. Separate directly observed facts from human interpretations. Do not collect or publish personal information. Obtain owner permission before recording or sharing any animal audio.

## Safety and welfare rules

- Default to quiet, brief playback and a single attempt.
- Provide an immediate stop/mute control.
- Never use sounds to startle, punish, restrain, or distress an animal.
- Stop if the cat moves away, hides, becomes tense, or otherwise disengages.
- No automated repeated playback.
- The app is not veterinary advice.

## Milestones

- [x] Intent-based synthetic cue prototype and GitHub Pages deployment.
- [x] Explicit scientific limitation and privacy notes.
- [x] Initial research architecture and data schema.
- [ ] Multilingual speech input evaluation.
- [ ] Curated, consented, annotated cat vocalization dataset.
- [ ] Baseline acoustic classifier with held-out evaluation.
- [ ] Context-aware model with uncertainty reporting.
- [ ] Controlled welfare-reviewed cue evaluation.
- [ ] Independent validation before any communication claims.

## Current scientific boundary

There is no validated universal cat language or reliable word-for-word human-to-cat translator. Cat vocalisations are context-dependent and individual. This project is exploratory research, not a proven translation product.
