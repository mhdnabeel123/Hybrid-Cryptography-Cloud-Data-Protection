import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
import argparse

def load_public_key(path):
    data = Path(path).read_bytes()
    return serialization.load_pem_public_key(data)

def encrypt_file(in_path, out_cipher_path, out_wrapped_key_path, public_key_path):
    plaintext = Path(in_path).read_bytes()
    aes_key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(aes_key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext, None)
    Path(out_cipher_path).write_bytes(nonce + ciphertext)
    public_key = load_public_key(public_key_path)
    wrapped_key = public_key.encrypt(
        aes_key,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
    )
    Path(out_wrapped_key_path).write_bytes(wrapped_key)
    print("Encryption complete.")
    print(f"Ciphertext => {out_cipher_path}")
    print(f"Wrapped AES key => {out_wrapped_key_path}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("infile")
    p.add_argument("--pub", default="public.pem")
    p.add_argument("--out", default="file.enc")
    p.add_argument("--wrapped", default="file.enc.key")
    args = p.parse_args()
    encrypt_file(args.infile, args.out, args.wrapped, args.pub)
