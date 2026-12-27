from tts_francais import normaliser


def test_abreviations():
    assert normaliser("M. Dupont et Mme Martin") == "Monsieur Dupont et Madame Martin"


def test_heure_et_pourcentage():
    assert normaliser("Il est 18h30, batterie à 5 %") == "Il est 18 heures 30, batterie à 5 pour cent"


def test_espaces():
    assert normaliser("  Bonjour \n à   tous ") == "Bonjour à tous"
