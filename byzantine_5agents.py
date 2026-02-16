"""
Quantum Byzantine Consensus - 5 Agent System
Scalable implementation supporting multiple agents and traitors
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

class QuantumByzantineProtocol:
    """
    Quantum Byzantine consensus protocol implementation
    Supports N agents with fault tolerance
    """
    
    def __init__(self, num_agents=5, shots=1000):
        """
        Initialize protocol
        
        Args:
            num_agents: Number of agents in the system
            shots: Number of measurement shots per experiment
        """
        self.num_agents = num_agents
        self.shots = shots
        self.simulator = AerSimulator()
        
    def create_ghz_state(self, num_qubits):
        """
        Create N-qubit GHZ state: |GHZ⟩ = (|00...0⟩ + |11...1⟩) / √2
        
        Args:
            num_qubits: Number of qubits to entangle
            
        Returns:
            QuantumCircuit: Circuit with GHZ state
        """
        qc = QuantumCircuit(num_qubits, num_qubits)
        
        # Hadamard on first qubit - creates superposition
        qc.h(0)
        
        # CNOT cascade - entangles all qubits
        for i in range(1, num_qubits):
            qc.cx(0, i)
            
        return qc
    
    def run_consensus(self, traitor_positions=[]):
        """
        Run consensus protocol with specified Byzantine agents
        
        Args:
            traitor_positions: List of traitor indices (e.g., [2, 4])
            
        Returns:
            dict: Measurement counts
        """
        # Create GHZ state
        qc = self.create_ghz_state(self.num_agents)
        
        # Apply Byzantine attacks (bit flips)
        for traitor in traitor_positions:
            if 0 <= traitor < self.num_agents:
                qc.x(traitor)
        
        # Measure all qubits
        qc.measure(range(self.num_agents), range(self.num_agents))
        
        # Run simulation
        job = self.simulator.run(qc, shots=self.shots)
        result = job.result()
        counts = result.get_counts()
        
        return counts
    
    def analyze_results(self, counts):
        """
        Analyze consensus results and detect traitors
        
        Args:
            counts: Measurement counts from quantum circuit
            
        Returns:
            dict: Analysis results with traitor detection
        """
        # Get most common measurement outcome
        most_common = max(counts, key=counts.get)
        
        # Convert binary string to list of bits (reverse for correct order)
        measurements = [int(bit) for bit in most_common[::-1]]
        
        # Check if all measurements agree
        unique_values = set(measurements)
        consensus = (len(unique_values) == 1)
        
        # Detect traitors (agents with minority bit value)
        traitors = []
        if not consensus:
            # Count 0s and 1s
            count_0 = measurements.count(0)
            count_1 = measurements.count(1)
            
            # Minority value indicates traitors
            traitor_value = 0 if count_0 < count_1 else 1
            traitors = [i for i, bit in enumerate(measurements) if bit == traitor_value]
            
        return {
            'measurements': measurements,
            'consensus': consensus,
            'traitors_detected': traitors,
            'counts': counts
        }

# ============= COMPREHENSIVE TEST =============

if __name__ == "__main__":
    print("="*70)
    print("QUANTUM BYZANTINE CONSENSUS - 5 AGENT SYSTEM")
    print("="*70)

    protocol = QuantumByzantineProtocol(num_agents=5, shots=1000)

    # Define test scenarios
    scenarios = [
        ([], "No traitors - All honest"),
        ([2], "1 Traitor: Agent 2"),
        ([1, 4], "2 Traitors: Agents 1 and 4"),
    ]

    results_summary = []

    # Run all scenarios
    for traitor_positions, description in scenarios:
        print(f"\n{'='*70}")
        print(f"SCENARIO: {description}")
        print('='*70)
        
        counts = protocol.run_consensus(traitor_positions)
        analysis = protocol.analyze_results(counts)
        
        # Display top 3 outcomes
        top_3 = dict(list(counts.items())[:3])
        print(f"Top outcomes: {top_3}")
        print(f"Measurements: {analysis['measurements']}")
        print(f"Consensus achieved: {analysis['consensus']}")
        
        if analysis['traitors_detected']:
            print(f"✗ Traitors detected at positions: {analysis['traitors_detected']}")
        else:
            print(f"✓ No traitors detected - consensus valid")
        
        results_summary.append({
            'scenario': description,
            'traitors_input': traitor_positions,
            'traitors_detected': analysis['traitors_detected'],
            'consensus': analysis['consensus']
        })

    # ============= VISUALIZATION =============

    print(f"\n{'='*70}")
    print("GENERATING VISUALIZATION...")
    print('='*70)

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle('5-Agent Quantum Byzantine Consensus Results', 
                 fontsize=16, fontweight='bold')

    for idx, (traitor_positions, description) in enumerate(scenarios):
        counts = protocol.run_consensus(traitor_positions)
        
        # Get top 8 outcomes for cleaner visualization
        top_counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True)[:8])
        
        ax = axes[idx]
        states = list(top_counts.keys())
        frequencies = list(top_counts.values())
        
        bars = ax.bar(states, frequencies, color='steelblue', edgecolor='black')
        ax.set_title(description, fontweight='bold', fontsize=11)
        ax.set_xlabel('Measurement Outcome', fontsize=9)
        ax.set_ylabel('Frequency (out of 1000)', fontsize=9)
        ax.tick_params(axis='x', rotation=45, labelsize=8)
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.savefig('byzantine_5agents_results.png', dpi=300, bbox_inches='tight')
    print("✓ Graph saved as 'byzantine_5agents_results.png'")
    plt.show()

    # ============= PERFORMANCE SUMMARY =============

    print(f"\n{'='*70}")
    print("PERFORMANCE SUMMARY")
    print('='*70)

    for result in results_summary:
        match = set(result['traitors_input']) == set(result['traitors_detected'])
        status = "✓ CORRECT" if match else "✗ MISMATCH"
        print(f"{result['scenario']:40} | Detection: {status}")

    print('='*70)
    print("5-AGENT PROTOCOL COMPLETE")
    print('='*70)
