import time
import csv
from Crypto.Util import number

def benchmark_rsa(bits):
    # 1. Key Generation
    start_gen = time.perf_counter()
    p = number.getPrime(bits // 2)
    q = number.getPrime(bits // 2)
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = pow(e, -1, phi)
    gen_time = time.perf_counter() - start_gen

    # 2. Encryption
    msg = 123456789
    start_enc = time.perf_counter()
    ciphertext = pow(msg, e, n)
    enc_time = time.perf_counter() - start_enc

    # 3. Decryption
    start_dec = time.perf_counter()
    decrypted = pow(ciphertext, d, n)
    dec_time = time.perf_counter() - start_dec

    return gen_time, enc_time, dec_time

# Parameters for evaluation
sizes = [512, 1024, 2048, 4096]
results = []

print(f"{'Key Size':<10} | {'Key Gen (s)':<15} | {'Encryption (s)':<15} | {'Decryption (s)':<15}")
print("-" * 65)

for b in sizes:
    g, e, d = benchmark_rsa(b)
    results.append([f"RSA-{b}", g, e, d])
    print(f"RSA-{b:<5} | {g:<15.6f} | {e:<15.6f} | {d:<15.6f}")

# --- Export to CSV (for Google Sheets) ---
with open('rsa_evaluation.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Key Size", "Key Generation (s)", "Encryption (s)", "Decryption (s)"])
    writer.writerows(results)

print("\n[Success] Results exported to 'rsa_evaluation.csv'. You can now upload this to Google Sheets.")