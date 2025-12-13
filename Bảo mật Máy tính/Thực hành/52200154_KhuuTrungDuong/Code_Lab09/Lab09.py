from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization, padding, hashes
from cryptography.hazmat.primitives.asymmetric import padding as rsa_padding
import os

def generate_key_pair(bits):
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=bits,
    )
    public_key = private_key.public_key()
    return private_key, public_key

def save_key_to_file(key, file_path, key_type='private'):
    try:
        if key_type == 'private':
            pem = key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption()
            )
        elif key_type == 'public':
            pem = key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
        else:
            raise ValueError("Key type must be 'private' or 'public'")

        with open(file_path, 'wb') as key_file:
            key_file.write(pem)
        print(f"Key saved to {file_path}")
    except Exception as e:
        print(f"Error saving key: {e}")

def load_key_from_file(file_path, key_type='private'):
    try:
        with open(file_path, 'rb') as key_file:
            key_data = key_file.read()
        
        if key_type == 'private':
            key = serialization.load_pem_private_key(key_data, password=None)
        elif key_type == 'public':
            key = serialization.load_pem_public_key(key_data)
        else:
            raise ValueError("Key type must be 'private' or 'public'")
        
        return key
    except Exception as e:
        print(f"Error loading key: {e}")
        return None

def encrypt_file(input_file_path, output_file_path, public_key_path):
    try:
        public_key = load_key_from_file(public_key_path, 'public')
        if public_key is None:
            raise ValueError("Public key could not be loaded")

        with open(input_file_path, 'rb') as f:
            data = f.read()

        encrypted_data = public_key.encrypt(
            data,
            rsa_padding.OAEP(
                mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        with open(output_file_path, 'wb') as f:
            f.write(encrypted_data)
        print(f"File encrypted and saved to {output_file_path}")
    except Exception as e:
        print(f"Error encrypting file: {e}")

def decrypt_file(input_file_path, output_file_path, private_key_path):
    try:
        private_key = load_key_from_file(private_key_path, 'private')
        if private_key is None:
            raise ValueError("Private key could not be loaded")

        with open(input_file_path, 'rb') as f:
            encrypted_data = f.read()

        decrypted_data = private_key.decrypt(
            encrypted_data,
            rsa_padding.OAEP(
                mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        with open(output_file_path, 'wb') as f:
            f.write(decrypted_data)
        print(f"File decrypted and saved to {output_file_path}")
    except Exception as e:
        print(f"Error decrypting file: {e}")

if __name__ == '__main__':
    bits = 2048  # You can change this to any valid bit size

    # Generate RSA key pair
    private_key, public_key = generate_key_pair(bits)

    # Save keys to files
    save_key_to_file(private_key, 'private_key.pem', 'private')
    save_key_to_file(public_key, 'public_key.pem', 'public')

    # Encrypt and decrypt example
    # Ensure 'input.txt' exists in the same directory before running
    encrypt_file('input.txt', 'encrypted.bin', 'public_key.pem')
    decrypt_file('encrypted.bin', 'decrypted.txt', 'private_key.pem')
