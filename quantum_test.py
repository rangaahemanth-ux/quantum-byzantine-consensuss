"""
Quantum Byzantine General - Basic 3-Agent Test
Comprehensive scenario testing for Byzantine fault detection
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def run_byzantine_test(traitor_position=None):
    """
    Run Byzantine consensus test
    
    Args:
        traitor_position: 0, 1, 2, or None
        
    Returns:
        dict: Test results with measurements and consensus status
    """
    # Create quantum circuit with 3 qubits
    qc = QuantumCircuit(3, 3)
    
    # Create GHZ entangled state
    qc.h(0)       # Hadamard on qubit 0
    qc.cx(0, 1)   # CNOT: qubit 0 controls qubit 1
    qc.cx(0, 2)   # CNOT: qubit 0 controls qubit 2
    
    # Apply traitor attack if specified
    if traitor_position is not None:
        qc.x(traitor_position)  # Bit flip attack
    
    # Measure all qubits
    qc.measure([0, 1, 2], [0, 1, 2])
    
    # Run simulation
    simulator = AerSimulator()
    job = simulator.run(qc, shots=100)
    result = job.result()
    counts = result.get_counts()
    
    # Analyze most common result
    most_common = max(counts, key=counts.get)
    agent_A = int(most_common[2])  # Rightmost bit
    agent_B = int(most_common[1])  # Middle bit
    agent_C = int(most_common[0])  # Leftmost bit
    
    return {
        'counts': counts,
        'measurements': {'A': agent_A, 'B': agent_B, 'C': agent_C},
        'consensus': (agent_A == agent_B == agent_C)
    }

# ============= MAIN EXECUTION =============

if __name__ == "__main__":
    print("=" * 60)
    print("QUANTUM BYZANTINE GENERAL - COMPREHENSIVE TEST")
    print("=" * 60)

    # Define test scenarios
    scenarios = [
        (None, "NO TRAITOR - All agents honest"),
        (0, "TRAITOR: Agent A (coin 0)"),
        (1, "TRAITOR: Agent B (coin 1)"),
        (2, "TRAITOR: Agent C (coin 2)")
    ]

    # Run all scenarios
    for traitor_pos, description in scenarios:
        print(f"\n📋 SCENARIO: {description}")
        print("-" * 60)
        
        result = run_byzantine_test(traitor_pos)
        
        print(f"Results: {result['counts']}")
        print(f"Measurements: A={result['measurements']['A']}, "
              f"B={result['measurements']['B']}, C={result['measurements']['C']}")
        
        if result['consensus']:
            print("✓ Consensus achieved - all agents agree")
        else:
            print("✗ Traitor detected - measurements don't match")
            
            # Identify the traitor
            measurements = result['measurements']
            if measurements['A'] != measurements['B']:
                if measurements['A'] != measurements['C']:
                    print("   → Agent A is the traitor!")
                else:
                    print("   → Agent B is the traitor!")
            else:
                print("   → Agent C is the traitor!")

    print("\n" + "=" * 60)
    print("TEST COMPLETE")
    print("=" * 60)
