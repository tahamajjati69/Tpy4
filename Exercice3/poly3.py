from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant

    @abstractmethod
    def payer(self) -> str:
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not self._valider_numero(numero):
            raise ValueError("Numéro de carte invalide (validation Luhn simplifiée).")
        self._numero = numero
        self._cvv = cvv

    def _valider_numero(self, numero: str) -> bool:
        total = 0
        inverse = numero[::-1]
        for i, ch in enumerate(inverse):
            if not ch.isdigit():
                return False
            n = int(ch)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        return total % 10 == 0

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué par Carte Bancaire se terminant par ****{self._numero[-4:]}"


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Adresse e-mail PayPal invalide.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué via PayPal ({self._email})"


class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué en crypto sur le réseau {self._reseau} (wallet {self._wallet_id[:6]}...)"


def traiter_paiements(paiements):
    for p in paiements:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "4539578763621486", "123"),
        CarteBancaire(59.99, "4485275742308327", "456"),
        PayPal(89.00, "client@example.com", "tok123"),
        PayPal(25.75, "test@paypal.fr", "tok456"),
        Crypto(300.0, "0xA3B4C5D6E7", "ETH"),
        Crypto(150.0, "1ABCD2345EFG", "BTC")
    ]

    traiter_paiements(paiements)
