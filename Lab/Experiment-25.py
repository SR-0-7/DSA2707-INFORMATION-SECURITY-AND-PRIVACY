# Experiment 25: Inspect TLS Certificate Metadata

import datetime as dt
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa

# --- Build a demo certificate ---
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "lab.example.com"),
                  x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Security Lab")])
cert = (x509.CertificateBuilder()
        .subject_name(name).issuer_name(name)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(dt.datetime(2026, 10, 1))
        .not_valid_after(dt.datetime(2027, 1, 10))
        .add_extension(x509.SubjectAlternativeName(
            [x509.DNSName("lab.example.com"), x509.DNSName("www.lab.example.com")]), critical=False)
        .sign(key, hashes.SHA256()))

# --- Inspect metadata ---
today = dt.datetime(2026, 12, 20, tzinfo=dt.timezone.utc)
days_left = (cert.not_valid_after_utc - today).days
san_ext = cert.extensions.get_extension_for_class(x509.SubjectAlternativeName)
san = san_ext.value.get_values_for_type(x509.DNSName)

print("Subject        :", cert.subject.rfc4514_string())
print("Issuer         :", cert.issuer.rfc4514_string())
print("Valid from     :", cert.not_valid_before_utc.date())
print("Valid until    :", cert.not_valid_after_utc.date(), f"({days_left} days left)")
print("SAN entries    :", ", ".join(san))
print("Key size       :", cert.public_key().key_size, "bits")
print("Signature hash :", cert.signature_hash_algorithm.name)
if cert.issuer == cert.subject: print("WARNING: self-signed certificate")
if days_left < 30:              print("WARNING: certificate expires within 30 days")
if cert.public_key().key_size < 2048: print("WARNING: weak key size")

# --- To inspect a live server (needs internet access) ---
# import ssl
# pem = ssl.get_server_certificate(("www.python.org", 443))
# cert = x509.load_pem_x509_certificate(pem.encode())