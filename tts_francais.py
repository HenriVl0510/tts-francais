"""Synthèse vocale française hors ligne (modèles ONNX Piper)."""
import argparse
import re
import wave
from pathlib import Path

VOIX_PAR_DEFAUT = "fr_FR-siwis-medium"
DOSSIER_MODELES = Path("models")

ABREVIATIONS = {
    r"\bM\.(?=\s)": "Monsieur",
    r"\bMme\b\.?": "Madame",
    r"\bMlle\b\.?": "Mademoiselle",
    r"\bDr\b\.?": "Docteur",
    r"\bPr\b\.?": "Professeur",
    r"\betc\.": "et cetera.",
}


def normaliser(texte: str) -> str:
    """Développe les abréviations et écritures mal lues."""
    for motif, mot in ABREVIATIONS.items():
        texte = re.sub(motif, mot, texte)
    texte = re.sub(r"(\d+)\s*h\s*(\d{2})\b", r"\1 heures \2", texte)
    texte = re.sub(r"(\d)\s*%", r"\1 pour cent", texte)
    return re.sub(r"\s+", " ", texte).strip()


class Synthetiseur:
    def __init__(self, voix: str = VOIX_PAR_DEFAUT, dossier: Path = DOSSIER_MODELES):
        from piper_tts import PiperVoice  # import tardif : normaliser() reste léger

        modele = Path(dossier) / f"{voix}.onnx"
        if not modele.exists():
            raise FileNotFoundError(
                f"Modèle absent : {modele}. Lance : "
                f"python -m piper_tts.download_voices {voix} --download-dir {dossier}"
            )
        self.voix = PiperVoice.load(modele)

    def vers_wav(self, texte: str, sortie: str, vitesse: float = 1.0) -> Path:
        """Écrit la voix dans un fichier WAV. vitesse > 1 : plus rapide."""
        from piper_tts import SynthesisConfig

        texte = normaliser(texte)
        if not texte:
            raise ValueError("Texte vide.")
        if vitesse <= 0:
            raise ValueError("La vitesse doit être positive.")
        config = SynthesisConfig(length_scale=1.0 / vitesse)
        with wave.open(str(sortie), "wb") as fichier:
            self.voix.synthesize_wav(texte, fichier, syn_config=config)
        return Path(sortie)


def main() -> None:
    parser = argparse.ArgumentParser(description="TTS français hors ligne")
    parser.add_argument("texte")
    parser.add_argument("-o", "--sortie", default="sortie.wav")
    parser.add_argument("--voix", default=VOIX_PAR_DEFAUT)
    parser.add_argument("--vitesse", type=float, default=1.0)
    args = parser.parse_args()
    try:
        chemin = Synthetiseur(args.voix).vers_wav(args.texte, args.sortie, args.vitesse)
    except (FileNotFoundError, ValueError) as erreur:
        parser.exit(1, f"Erreur : {erreur}\n")
    print(f"Audio écrit : {chemin}")


if __name__ == "__main__":
    main()
