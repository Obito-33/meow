# MEOW audio classification baseline

This is a research scaffold, not a trained production model. It classifies broad, directly annotated vocalization *types* from WAV recordings. It must not be used to infer a cat's exact intention, mood, health, or a human-language sentence.

## Data

Use the metadata template in `data/cat_observations_template.csv`. Required fields for training are `sample_id`, `anonymous_cat_id`, `audio_path`, `consent_status`, and `vocalization_label`. Labels are limited to observable acoustic categories such as `meow`, `purr`, `trill`, `hiss_growl`, and `other`. Keep the annotation uncertainty in the other metadata columns. Only use recordings with `consent_status=approved` and permission to use them for model training.

Audio files must be uncompressed PCM WAV (16-bit or 32-bit integer PCM), mono or stereo. Keep them outside the public repository unless explicit publication permission exists. Use anonymized paths in a private local manifest.

## Train

Install dependencies with `python -m pip install -r ml/requirements.txt`, then run:

`python ml/train_classifier.py --csv data/cat_observations_template.csv --output model/meow-vocal-type.joblib`

The script refuses to train without sufficient approved samples from multiple cats. It uses a group holdout split by cat, reports balanced accuracy and a classification report, then saves the model and metadata. Do not interpret a score from a tiny or unrepresentative dataset as general performance.

## Scope

Features are simple time-domain signal summaries. This is only a transparent baseline to test the dataset pipeline. A serious model will require larger, diverse recordings, richer spectral features, independent annotators, held-out cats and external validation. Never expose predictions as certainty; retain an unknown/low-confidence outcome.

## Run a single prediction

`python ml/train_classifier.py --predict path/to/consented.wav --model model/meow-vocal-type.joblib`

The prediction is a tentative vocalization-type estimate only. It is not a translation.
