from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.signature import Signature

# Minimal implementation of the logic to test without triggering full app imports
def create_nonce_message(address: str, nonce: str) -> str:
    return f"Sign this message to authenticate with Sarpoy.\n\nNonce: {nonce}\nWallet: {address}"

def verify_signature(address: str, nonce: str, signature: str) -> bool:
    try:
        message = create_nonce_message(address, nonce)
        pubkey = Pubkey.from_string(address)
        sig = Signature.from_string(signature)
        return sig.verify(bytes(pubkey), message.encode("utf-8"))
    except ValueError:
        return False

def test_verify_signature():
    kp = Keypair()
    address = str(kp.pubkey())
    nonce = "test-nonce"
    message = create_nonce_message(address, nonce)
    sig = kp.sign_message(message.encode("utf-8"))
    sig_str = str(sig)

    assert verify_signature(address, nonce, sig_str) is True
    assert verify_signature(address, nonce, "1111111111111111111111111111111111111111111111111111111111111111") is False
    assert verify_signature(address, "wrong-nonce", sig_str) is False