from cqo.state import ChromaticState
from cqo.system import QuantumSystem

print("--- CQO Python Validation ---")

state = ChromaticState(1, 0, 0)
print(f"Initial State: [{state.vector[0]:.4f}, {state.vector[1]:.4f}, {state.vector[2]:.4f}]")

shear = state.interact(0.5)
print(f"Applying Shear(0.5)...")
print(f"New State:     [{state.vector[0]:.4f}, {state.vector[1]:.4f}, {state.vector[2]:.4f}]")
print(f"Shear Metric:  {shear:.4f}")

# C0 = cos(0.5) = 0.8776
# C2 = sin(0.5) = 0.4794
if abs(shear - 0.4794) < 0.001:
    print("PASS: Math matches expected ontology.")
else:
    print("FAIL: Math deviation detected.")

sysA = QuantumSystem('A')
sysB = QuantumSystem('B')
sysA.entangle(sysB)
corr = sysA.check_correlation()
print(f"Entanglement Check: {corr:.4f} (Expected ~1.0000)")
