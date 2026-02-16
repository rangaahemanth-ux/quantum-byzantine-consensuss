"""
Performance Benchmark Suite
Tests scalability and detection accuracy across different system sizes
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
import time
import random

def benchmark_detection_rate(num_agents, num_trials=100):
    """
    Test detection rate for a given number of agents
    
    Args:
        num_agents: Number of agents in the system
        num_trials: Number of test runs
        
    Returns:
        float: Detection success rate (0.0 to 1.0)
    """
    simulator = AerSimulator()
    detection_success = 0
    
    for trial in range(num_trials):
        # Create GHZ state
        qc = QuantumCircuit(num_agents, num_agents)
        qc.h(0)
        for i in range(1, num_agents):
            qc.cx(0, i)
        
        # Random traitor position
        traitor = random.randint(0, num_agents - 1)
        qc.x(traitor)
        
        # Measure
        qc.measure(range(num_agents), range(num_agents))
        
        # Run single shot
        job = simulator.run(qc, shots=1)
        result = job.result()
        counts = result.get_counts()
        outcome = list(counts.keys())[0]
        measurements = [int(bit) for bit in outcome[::-1]]
        
        # Check if traitor was detected (not all measurements are same)
        if len(set(measurements)) > 1:
            detection_success += 1
    
    return detection_success / num_trials

# ============= MAIN BENCHMARK =============

if __name__ == "__main__":
    print("="*60)
    print("SCALABILITY BENCHMARK")
    print("Testing quantum Byzantine protocol across different system sizes")
    print("="*60)

    # Test different agent counts
    agent_counts = [3, 5, 7, 9, 11]
    detection_rates = []
    execution_times = []

    for n in agent_counts:
        print(f"\nTesting {n} agents (100 trials)...")
        
        start_time = time.time()
        rate = benchmark_detection_rate(n, num_trials=100)
        elapsed = time.time() - start_time
        
        detection_rates.append(rate * 100)
        execution_times.append(elapsed)
        
        print(f"  Detection rate: {rate*100:.1f}%")
        print(f"  Execution time: {elapsed:.2f}s")

    # ============= VISUALIZATION =============

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle('Scalability Analysis - Quantum Byzantine Protocol', 
                 fontsize=14, fontweight='bold')

    # Detection rate plot
    ax1.plot(agent_counts, detection_rates, 'o-', linewidth=2, 
             markersize=8, color='steelblue', label='Detection Rate')
    ax1.axhline(y=100, color='green', linestyle='--', alpha=0.5, label='Perfect Detection')
    ax1.set_xlabel('Number of Agents', fontsize=11)
    ax1.set_ylabel('Detection Rate (%)', fontsize=11)
    ax1.set_title('Detection Accuracy vs. System Size', fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(95, 105)
    ax1.legend()

    # Execution time plot
    ax2.plot(agent_counts, execution_times, 'o-', linewidth=2, 
             markersize=8, color='coral', label='Execution Time')
    ax2.set_xlabel('Number of Agents', fontsize=11)
    ax2.set_ylabel('Execution Time (seconds)', fontsize=11)
    ax2.set_title('Performance Scaling', fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.savefig('scalability_benchmark.png', dpi=300, bbox_inches='tight')
    print("\n✓ Benchmark saved as 'scalability_benchmark.png'")
    plt.show()

    # ============= SUMMARY TABLE =============

    print("\n" + "="*60)
    print("BENCHMARK SUMMARY")
    print("="*60)
    print(f"{'Agents':<10} {'Detection Rate':<20} {'Time (s)':<15}")
    print("-"*60)
    for i, n in enumerate(agent_counts):
        print(f"{n:<10} {detection_rates[i]:>6.1f}%{'':<13} {execution_times[i]:>6.2f}")
    print("="*60)
