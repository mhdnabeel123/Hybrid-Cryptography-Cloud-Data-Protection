from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
import argparse

def load_private_key(path):
    data = Path(path).read_bytes()
    return serialization.load_pem_private_key(data, password=None)

def decrypt_file(cipher_path, wrapped_key_path, private_key_path, out_plain_path):
    wrapped_key = Path(wrapped_key_path).read_bytes()
    data = Path(cipher_path).read_bytes()
    nonce = data[:12]
    ciphertext = data[12:]
    private_key = load_private_key(private_key_path)
    aes_key = private_key.decrypt(
        wrapped_key,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
    )
    aesgcm = AESGCM(aes_key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
    Path(out_plain_path).write_bytes(plaintext)
    print("Decryption complete.")
    print(f"Plaintext => {out_plain_path}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cipher")
    p.add_argument("--wrapped", default="file.enc.key")
    p.add_argument("--priv", default="private.pem")
    p.add_argument("--out", default="file.dec")
    args = p.parse_args()
    decrypt_file(args.cipher, args.wrapped, args.priv, args.out)
