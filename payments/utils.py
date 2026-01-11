import hmac
import hashlib


def build_signature(secret: str, reference: str, status: str, amount: str) -> str:
    """
    Signature HMAC untuk demo webhook.
    amount dikirim sebagai string (mis "20000.00") agar konsisten.
    """
    message = f"{reference}|{status}|{amount}".encode("utf-8")
    return hmac.new(secret.encode("utf-8"), message, hashlib.sha256).hexdigest()


def verify_signature(secret: str, reference: str, status: str, amount: str, signature: str) -> bool:
    expected = build_signature(secret, reference, status, amount)
    return hmac.compare_digest(expected, signature or "")