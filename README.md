# RSA Performance & Complexity Analysis

This project implements the RSA algorithm to evaluate the computational time complexity of its core operations across different key sizes (RSA-512, RSA-1024, RSA-2048, and RSA-4096).

## Experiment Objectives
- Implement RSA for secure message encryption and digital signatures.
- Evaluate performance for Key Generation, Encryption, Decryption, Signing, and Verification.
- Analyze the impact of increasing modulus ($n$) bit-length on execution time.

## Performance Results (RSA-1024)
Based on the testing with provided primes $p$ and $q$:
- **Key Generation**: ~0.000009s
- **Encryption**: ~0.000037s
- **Decryption**: ~0.004263s
- **Signing**: ~0.003424s
- **Verification**: ~0.000059s

## Complexity Analysis
- **Encryption/Verification**: $O(k^2)$ or $O(k^3)$ depending on implementation. It is significantly faster due to the small public exponent ($e=65537$).
- **Decryption/Signing**: $O(k^3)$. These operations are slower as they involve a large private exponent ($d$).
- **Key Generation**: $O(k^4)$ due to the complexity of primality testing (Miller-Rabin).