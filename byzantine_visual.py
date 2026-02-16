"""
Quantum Byzantine General - Visualization
Creates professional graphs showing detection results
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

def run_byzantine_test(traitor_position=None, shots=1000):
    """
    Run Byzantine consensus test with specified shots
    
    Args:
        traitor_position: 0, 1, 2, or None
        shots: Number of measurements (default: 1000)
        
    Returns:
        dict: Measurement counts
    """
    qc = QuantumCircuit(3, 3)
    qc.h(0)
    qc.cx(0, 1)
    qc.cx(0, 2)
    
    if traitor_position is not None:
        qc.x(traitor_position)
    
    qc.measure([0, 1, 2], [0, 1, 2])
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=shots)
    result = job.result()
    counts = result.get_counts()
    
    return counts

# ============= VISUALIZATION =============

if __name__ == "__main__":
    # Define scenarios
    scenarios = {
        'No Traitor': None,
        'Traitor: Agent A': 0,
        'Traitor: Agent B': 1,
        'Traitor: Agent C': 2
    }

    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Quantum Byzantine General - Detection Results', 
                 fontsize=16, fontweight='bold')

    # Run tests and create visualizations
    for idx, (title, traitor_pos) in enumerate(scenarios.items()):
        ax = axes[idx // 2, idx % 2]
        
        # Run test
        counts = run_byzantine_test(traitor_pos, shots=1000)
        
        # Plot results
        states = list(counts.keys())
        frequencies = list(counts.values())
        
        bars = ax.bar(states, frequencies, color='steelblue', edgecolor='black')
        ax.set_title(title, fontweight='bold', fontsize=12)
        ax.set_xlabel('Measurement Outcome', fontsize=10)
        ax.set_ylabel('Frequency (out of 1000)', fontsize=10)
        ax.set_ylim(0, 600)
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontsize=9)

    plt.tight_layout()
    plt.savefig('byzantine_results.png', dpi=300, bbox_inches='tight')
    print("✓ Graph saved as 'byzantine_results.png'")
    plt.show()

    print("\n" + "="*60)
    print("VISUALIZATION COMPLETE")
    print("Check your folder for 'byzantine_results.png'")
    print("="*60)
