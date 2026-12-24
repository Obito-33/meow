# MEOW dataset preparation

This folder contains only a schema/template. It does not contain real cat recordings or a trained model.

Before adding audio:
1. Get the animal owner's explicit permission for recording and the intended research use.
2. Use an anonymous cat ID; do not include owner names, addresses, faces, or location metadata.
3. Record natural vocalisations only. Do not provoke, frighten, restrain, or repeatedly expose a cat to sounds.
4. Store the original audio securely outside the public repository unless sharing permission and licensing explicitly allow publication.
5. Keep observation separate from interpretation. Example: "ears turned sideways" is an observation; "angry" is an interpretation and should not be treated as ground truth.
6. Preserve uncertainty and annotator disagreement. Do not assign a precise human sentence to a meow.
7. Use a held-out set split by cat, not merely by clip, when evaluating models. This reduces leakage from the same animal appearing in training and test sets.

The CSV template is a metadata schema only. The audio_path field should point to a separately stored, consented recording; never commit private recordings or personal data here.
