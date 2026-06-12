import time
import numpy as np
import matplotlib.pyplot as plt
from stream_cipher import rc4_encrypt
from block_cipher import aes_encrypt

# Penyediaan Data Ujian (Simulasi Saiz Fail)
data_1kb = "A" * 1024
data_100kb = "A" * 102400
data_1mb = "A" * 1024000  
test_key = "secretkey123456"

print("--- Menjalankan Benchmarking Prestasi Mula ---")

# Pengukuran Masa Stream Cipher (RC4)
start = time.time()
rc4_encrypt(test_key, data_1kb)
time_rc4_1kb = time.time() - start

start = time.time()
rc4_encrypt(test_key, data_100kb)
time_rc4_100kb = time.time() - start

start = time.time()
rc4_encrypt(test_key, data_1mb)
time_rc4_1mb = time.time() - start

# Pengukuran Masa Block Cipher (AES)
start = time.time()
aes_encrypt(test_key, data_1kb)
time_aes_1kb = time.time() - start

start = time.time()
aes_encrypt(test_key, data_100kb)
time_aes_100kb = time.time() - start

start = time.time()
aes_encrypt(test_key, data_1mb)
time_aes_1mb = time.time() - start

print(f"RC4 (1KB): {time_rc4_1kb:.6f}s | AES (1KB): {time_aes_1kb:.6f}s")
print(f"RC4 (100KB): {time_rc4_100kb:.6f}s | AES (100KB): {time_aes_100kb:.6f}s")
print(f"RC4 (1MB): {time_rc4_1mb:.6f}s | AES (1MB): {time_aes_1mb:.6f}s")

# Penjanaan Graf Frekuensi Bait
print("\n--- Menjana Graf Analisis Frekuensi Bait ---")
sample_text = "FUNDAMENTAL OF CRYPTOGRAPHY " * 500  

rc4_out = rc4_encrypt(test_key, sample_text)
aes_out = list(aes_encrypt(test_key, sample_text))

rc4_counts = np.bincount(rc4_out, minlength=256)
aes_counts = np.bincount(aes_out, minlength=256)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

ax1.bar(range(256), rc4_counts, color='blue', alpha=0.7)
ax1.set_title('Byte Frequency Distribution - Stream Cipher (RC4-like)')
ax1.set_xlabel('Byte Value (0-255)')
ax1.set_ylabel('Frequency')

ax2.bar(range(256), aes_counts, color='red', alpha=0.7)
ax2.set_title('Byte Frequency Distribution - Block Cipher (AES-128)')
ax2.set_xlabel('Byte Value (0-255)')
ax2.set_ylabel('Frequency')

plt.tight_layout()
plt.show()