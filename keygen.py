from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from pathlib import Path

def generate_rsa_keypair(private_path="private.pem", public_path="public.pem", bits=2048):
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=bits)
    priv_bytes = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    Path(private_path).write_bytes(priv_bytes)
    pub_bytes = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    Path(public_path).write_bytes(pub_bytes)
    print(f"Generated keys: {private_path}, {public_path}")

if __name__ == "__main__":
    generate_rsa_keypair()
