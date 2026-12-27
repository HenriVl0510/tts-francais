# tts-francais

Moteur de synthèse vocale (TTS) français, local et open-source, basé sur des modèles ONNX légers (Piper). Hors ligne après téléchargement de la voix, sans API cloud.

> Projet en tout début de développement.

## Installation

```bash
pip install -r requirements.txt
python -m piper_tts.download_voices fr_FR-siwis-medium --download-dir models
```

## Utilisation

```bash
python tts_francais.py "Bonjour à tous." -o bonjour.wav --vitesse 1.1
```

```python
from tts_francais import Synthetiseur

Synthetiseur().vers_wav("Il est 18h30.", "heure.wav")
```

## Tests

```bash
pip install pytest
python -m pytest
```

## À faire

- Normaliser davantage (sigles, dates, unités)
- Lecture directe sur les haut-parleurs
- API pour intégration dans une application
- Vérifier la licence de chaque voix

## Licence

Code distribué sous licence [GPL-3.0](LICENSE).
