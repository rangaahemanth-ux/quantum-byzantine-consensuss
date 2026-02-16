"""
Quantum Circuit Diagram Generator
Creates visual representation of the quantum circuit
"""

from qiskit import QuantumCircuit
from qiskit.visualization import circuit_drawer
import matplotlib.pyplot as plt

# Create the GHZ state circuit with Byzantine attack
qc = QuantumCircuit(3, 3)

# Label qubits
qc.name = "Byzantine Detection Circuit"

# Create GHZ entanglement
qc.h(0)       # Hadamard gate on qubit 0
qc.cx(0, 1)   # CNOT: control=0, target=1
qc.cx(0, 2)   # CNOT: control=0, target=2
qc.barrier()  # Visual separator

# Byzantine attack (Agent C flips bit)
qc.x(2)       # X gate (bit flip) on qubit 2
qc.barrier()

# Measurement
qc.measure([0, 1, 2], [0, 1, 2])

# Generate circuit diagram
print("Generating quantum circuit diagram...")
fig = circuit_drawer(qc, 
                     output='mpl', 
                     style='iqp',
                     fold=-1,
                     initial_state=True,
                     plot_barriers=True)

plt.savefig('quantum_circuit.png', dpi=300, bbox_inches='tight')
print("✓ Circuit diagram saved as 'quantum_circuit.png'")
plt.show()

# Also print text representation
print("\nText representation:")
print(qc)
