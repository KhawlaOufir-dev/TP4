"""Exercice 3 : système de paiement polymorphique (simulation uniquement)."""
from abc import ABC, abstractmethod
import math
import re


class Paiement(ABC):
    @abstractmethod
    def payer(self, montant):
        """Simule le paiement du montant indiqué."""
        raise NotImplementedError


def _valider_montant(montant):
    try:
        montant = float(montant)
    except (TypeError, ValueError):
        raise ValueError("Le montant doit être un nombre.") from None
    if not math.isfinite(montant) or montant <= 0:
        raise ValueError("Le montant doit être strictement positif et fini.")
    return montant


class CarteBancaire(Paiement):
    def __init__(self, titulaire, numero_carte):
        if not isinstance(titulaire, str) or not titulaire.strip():
            raise ValueError("Le nom du titulaire est obligatoire.")
        numero = re.sub(r"[ -]", "", str(numero_carte))
        if not numero.isdigit() or not 12 <= len(numero) <= 19:
            raise ValueError("Le numéro doit contenir entre 12 et 19 chiffres.")
        self.titulaire = titulaire.strip()
        self.numero_carte = numero

    def payer(self, montant):
        montant = _valider_montant(montant)
        return f"Paiement de {montant:.2f} DH simulé par carte bancaire ({self.titulaire})."


class PayPal(Paiement):
    def __init__(self, adresse_email):
        if not isinstance(adresse_email, str) or not re.fullmatch(
            r"[^\s@]+@[^\s@]+\.[^\s@]+", adresse_email
        ):
            raise ValueError("Adresse e-mail PayPal invalide.")
        self.adresse_email = adresse_email

    def payer(self, montant):
        montant = _valider_montant(montant)
        return f"Paiement de {montant:.2f} DH simulé avec PayPal ({self.adresse_email})."


class Crypto(Paiement):
    def __init__(self, adresse_portefeuille, devise="BTC"):
        if not isinstance(adresse_portefeuille, str) or len(adresse_portefeuille.strip()) < 8:
            raise ValueError("Adresse de portefeuille invalide.")
        devise = devise.upper()
        if devise not in {"BTC", "ETH"}:
            raise ValueError("Devise non prise en charge (BTC ou ETH).")
        self.adresse_portefeuille = adresse_portefeuille.strip()
        self.devise = devise

    def payer(self, montant):
        montant = _valider_montant(montant)
        return f"Paiement de {montant:.2f} DH simulé en {self.devise}."


def traiter_paiements(moyens_paiement, montant):
    """Applique le même appel à chaque objet, sans test de type."""
    return [moyen.payer(montant) for moyen in moyens_paiement]


if __name__ == "__main__":
    moyens = [
        CarteBancaire("Amina", "123456789012"),
        PayPal("amina@example.com"),
        Crypto("0x123456789abcdef", "ETH"),
    ]
    for resultat in traiter_paiements(moyens, 150):
        print(resultat)
