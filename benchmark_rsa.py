import time
import secrets

def generate_simple_keys(p, q):
    """Generates n, phi, e, and d given primes p and q."""
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    # Modular multiplicative inverse of e modulo phi
    d = pow(e, -1, phi)
    return n, e, d

def evaluate_rsa(bits, p_val=None, q_val=None):
    print(f"\n--- Evaluating RSA-{bits} ---")
    
    # 1. Key Generation Performance
    start_gen = time.perf_counter()
    if p_val and q_val:
        p, q = p_val, q_val
    else:
        # Placeholder for actual prime generation logic (e.g., using Crypto library)
        # For a manual implementation, we use secrets for demonstration
        p = secrets.randbits(bits // 2)
        q = secrets.randbits(bits // 2)
    
    n, e, d = generate_simple_keys(p, q)
    gen_time = time.perf_counter() - start_gen
    print(f"Key Generation Time: {gen_time:.6f}s")

    # 2. Encryption Performance
    message = 420691337 # Sample integer message
    start_enc = time.perf_counter()
    ciphertext = pow(message, e, n)
    enc_time = time.perf_counter() - start_enc
    print(f"Encryption Time: {enc_time:.6f}s")

    # 3. Decryption Performance
    start_dec = time.perf_counter()
    decrypted = pow(ciphertext, d, n)
    dec_time = time.perf_counter() - start_dec
    print(f"Decryption Time: {dec_time:.6f}s")

    # 4. Signing (Same as Decryption: Message^d mod n)
    start_sign = time.perf_counter()
    signature = pow(message, d, n)
    sign_time = time.perf_counter() - start_sign
    print(f"Signing Time: {sign_time:.6f}s")

    # 5. Verification (Same as Encryption: Signature^e mod n)
    start_verify = time.perf_counter()
    verified_msg = pow(signature, e, n)
    verify_time = time.perf_counter() - start_verify
    print(f"Verification Time: {verify_time:.6f}s")

    return [bits, gen_time, enc_time, dec_time]

# Provided values for RSA-1024
prof_p = 9613034531358350457419158128061542790930984559499621582258315087964794045505647063849125716018034750312098666606492420191808780667421096063354219926661209
prof_q = 12060191957231446918276794204450896001555925054637033936061798321731482148483764659215389453209175225273226830107120695604602513887145524969000359660045617

# Run for RSA-1024 specifically
evaluate_rsa(1024, prof_p, prof_q)

# You can add calls for 512, 2048, and 4096 here