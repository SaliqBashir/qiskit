from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Create Bell state circuit
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# Run simulation
sim = AerSimulator()
result = sim.run(transpile(qc, sim), shots=1024).result()
counts = result.get_counts()

# Convert counts to probabilities
states = ['00', '01', '10', '11']
total = sum(counts.values())
values = [counts.get(s, 0) / total for s in states]

# Plot
plt.figure(figsize=(8,5))

plt.plot(
    states,
    values,
    '-o',
    color='#8019f6',
    markeredgecolor='#666666'
)

plt.xlabel('Measurement Outcome', color='#666666')
plt.ylabel('Probability', color='#666666')
plt.title('Bell State Measurement Probabilities', color='#666666')

plt.grid(True, color='#666666', alpha=0.3)
plt.tick_params(colors='#666666')

ax = plt.gca()
for spine in ax.spines.values():
    spine.set_color('#666666')

# Adjust scale so 0 is slightly above bottom and 0.5 near top
plt.ylim(-0.05, 0.55)

# Save graph
plt.savefig("bell_state_probabilities.png", dpi=300)

print("Graph saved as bell_state_probabilities.png")