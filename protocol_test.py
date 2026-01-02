from cqo import QuantumSystem, FileSealer, QKDSession, NoiseEngine

print("--- CQO Protocol Layer Test (Python) ---")

# 1. Test Sealing (Determinism)
hash_str = "a3f5c2d100000000"
seal1 = FileSealer.seal(hash_str)
seal2 = FileSealer.seal(hash_str)

print(f"Seal 1: [{seal1.vector[0]:.4f},{seal1.vector[1]:.4f},{seal1.vector[2]:.4f}]")

if FileSealer.verify(seal2, hash_str):
    print("PASS: Sealing is Deterministic.")
else:
    print("FAIL: Sealing Logic Broken.")

# 2. Test QKD
alice = QuantumSystem('Alice')
bob = QuantumSystem('Bob')
qkd = QKDSession(alice, bob)

result = qkd.negotiate_key(32)
# Access dict keys correctly
success = result['success']
is_secure = result['is_secure']
key = result['key']

print(f"QKD Result: Success={success}, Secure={is_secure}")
print(f"Key Sample: {key[:8]}...")

if success and len(key) == 32:
    print("PASS: QKD Handshake Complete.")
else:
    print("FAIL: QKD Negotiation Failed.")

# 3. Test Noise
noise = NoiseEngine()
print(f"Noise Drift: {noise.drift():.4f}")
print(f"Noise Drift: {noise.drift():.4f}")
