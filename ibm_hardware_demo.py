"""
Byzantine Consensus on IBM Quantum Hardware
Complete implementation with simulator and hardware comparison
Author: Ranga Hemanth Venkata
FINAL FIX: Updated for SamplerV2 result structure
"""

from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit_aer import AerSimulator
from ibm_config import IBM_TOKEN
import matplotlib.pyplot as plt
from datetime import datetime
import os

class IBMByzantineHardware:
    """Byzantine consensus on IBM Quantum hardware"""
    
    def __init__(self):
        """Initialize IBM Quantum connection"""
        print("Connecting to IBM Quantum...")
        self.service = QiskitRuntimeService(channel="ibm_quantum_platform")
        print("✓ Connected!")
        
        # Create results directory if it doesn't exist
        if not os.path.exists('results'):
            os.makedirs('results')
    
    def list_backends(self):
        """Show available quantum computers"""
        print("\n" + "=" * 70)
        print("AVAILABLE QUANTUM COMPUTERS")
        print("=" * 70)
        
        for backend in self.service.backends():
            status = backend.status()
            if status.operational:
                queue_info = f" ({status.pending_jobs} jobs in queue)" if status.pending_jobs > 0 else " (✓ empty queue)"
                print(f"  • {backend.name} - {backend.num_qubits} qubits{queue_info}")
    
    def create_circuit(self, num_agents=3, traitors=[]):
        """Create Byzantine consensus quantum circuit"""
        qc = QuantumCircuit(num_agents, num_agents)
        
        # Create GHZ entangled state
        qc.h(0)
        for i in range(1, num_agents):
            qc.cx(0, i)
        
        qc.barrier(label='GHZ')
        
        # Apply Byzantine attacks
        if traitors:
            for t in traitors:
                qc.x(t)
            qc.barrier(label='Attack')
        
        # Measure all qubits
        qc.measure(range(num_agents), range(num_agents))
        
        return qc
    
    def analyze_results(self, counts, num_agents, expected_traitors):
        """Analyze detection results"""
        most_common = max(counts, key=counts.get)
        measurements = [int(bit) for bit in most_common[::-1]]
        
        # Detect traitors (minority bit value)
        detected_traitors = []
        if len(set(measurements)) > 1:
            count_0 = measurements.count(0)
            count_1 = measurements.count(1)
            minority_val = 0 if count_0 < count_1 else 1
            detected_traitors = [i for i, bit in enumerate(measurements) if bit == minority_val]
        
        # Check accuracy
        correct = set(detected_traitors) == set(expected_traitors)
        
        return {
            'measurements': measurements,
            'detected': detected_traitors,
            'expected': expected_traitors,
            'correct': correct
        }
    
    def run_on_simulator(self, num_agents=3, traitors=[], shots=1024):
        """Run on local Aer simulator (fast and free)"""
        print("\n" + "=" * 70)
        print("RUNNING ON LOCAL QUANTUM SIMULATOR")
        print("=" * 70)
        
        # Use local Aer simulator
        backend = AerSimulator()
        print(f"Backend: AerSimulator (Local, unlimited)")
        
        # Create circuit
        qc = self.create_circuit(num_agents, traitors)
        print(f"Configuration: {num_agents} agents, traitors at {traitors}")
        
        # Transpile
        transpiled = transpile(qc, backend)
        print(f"Circuit depth: {transpiled.depth()}")
        print(f"Total gates: {sum(transpiled.count_ops().values())}")
        
        # Run
        print("\nExecuting...")
        job = backend.run(transpiled, shots=shots)
        result = job.result()
        counts = result.get_counts()
        
        # Display results
        print("\nTop measurement outcomes:")
        for outcome, count in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {outcome}: {count}")
        
        # Analyze
        analysis = self.analyze_results(counts, num_agents, traitors)
        
        print(f"\nDetection Results:")
        print(f"  Detected traitors: {analysis['detected']}")
        print(f"  Expected traitors: {analysis['expected']}")
        print(f"  Status: {'✅ CORRECT' if analysis['correct'] else '❌ INCORRECT'}")
        
        return counts, transpiled, analysis
    
    def run_on_hardware(self, num_agents=3, traitors=[], shots=1024, backend_name='ibm_torino'):
        """Run on REAL quantum hardware"""
        print("\n" + "=" * 70)
        print("🚀 RUNNING ON REAL QUANTUM HARDWARE")
        print("=" * 70)
        
        # Get real backend
        backend = self.service.backend(backend_name)
        
        status = backend.status()
        print(f"Backend: {backend.name}")
        print(f"Qubits: {backend.num_qubits}")
        print(f"Queue: {status.pending_jobs} jobs waiting")
        
        if status.pending_jobs > 50:
            print("\n⚠️  WARNING: Long queue detected!")
            print("This may take 30+ minutes. Consider trying a different backend.")
            proceed = input("Continue anyway? (yes/no): ")
            if proceed.lower() != 'yes':
                print("Cancelled. Try a different backend or wait for off-peak hours.")
                return None, None, None
        
        # Create circuit
        qc = self.create_circuit(num_agents, traitors)
        
        # Transpile for hardware topology
        print("\nOptimizing circuit for hardware topology...")
        transpiled = transpile(qc, backend, optimization_level=3)
        
        print(f"Original depth: {qc.depth()}")
        print(f"Optimized depth: {transpiled.depth()}")
        
        # Run on hardware - FINAL FIX for SamplerV2
        print(f"\n📡 Submitting to {backend.name}...")
        print("This will use your IBM Quantum time allocation.")
        
        # Create sampler with the service (not backend)
        sampler = Sampler(mode=backend)
        
        # Run the transpiled circuit
        job = sampler.run([transpiled], shots=shots)
        
        job_id = job.job_id()
        print(f"\n✅ Job submitted!")
        print(f"Job ID: {job_id}")
        print(f"Monitor: https://quantum.ibm.com/jobs/{job_id}")
        print("\n⏳ Waiting for quantum computer...")
        print("(This may take several minutes)")
        
        # Wait for result
        try:
            result = job.result()
        except Exception as e:
            print(f"\n❌ Error getting results: {e}")
            print(f"Check job status at: https://quantum.ibm.com/jobs/{job_id}")
            return None, None, None
        
        # Parse results - CORRECTED for SamplerV2 DataBin structure
        pub_result = result[0]
        data = pub_result.data
        
        # The measurement key in DataBin is the classical register name (usually 'c' or 'meas')
        # Try common names
        counts = {}
        
        # Get the classical register name from the circuit
        classical_register_name = transpiled.cregs[0].name if transpiled.cregs else 'c'
        
        # Access measurements using the register name
        if hasattr(data, classical_register_name):
            measurements = getattr(data, classical_register_name)
            # Convert BitArray to counts dictionary
            counts_dict = measurements.get_counts()
            for bitstring, count in counts_dict.items():
                counts[bitstring] = count
        else:
            # Fallback: try to access any attribute that looks like measurement data
            print(f"Available data attributes: {dir(data)}")
            # Try 'c' as default
            if hasattr(data, 'c'):
                measurements = data.c
                counts_dict = measurements.get_counts()
                for bitstring, count in counts_dict.items():
                    counts[bitstring] = count
            else:
                print("⚠️  Could not automatically parse measurement data")
                print("Available attributes:", [attr for attr in dir(data) if not attr.startswith('_')])
                return None, None, None
        
        print("\n" + "=" * 70)
        print("🎉 RESULTS FROM REAL QUANTUM HARDWARE")
        print("=" * 70)
        
        print("\nTop measurement outcomes:")
        for outcome, count in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {outcome}: {count}")
        
        # Analyze
        analysis = self.analyze_results(counts, num_agents, traitors)
        
        print(f"\nDetection Results:")
        print(f"  Detected traitors: {analysis['detected']}")
        print(f"  Expected traitors: {analysis['expected']}")
        print(f"  Status: {'✅ CORRECT' if analysis['correct'] else '❌ INCORRECT'}")
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"results/ibm_hardware_{backend.name}_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("IBM QUANTUM HARDWARE RESULTS\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"Backend: {backend.name}\n")
            f.write(f"Job ID: {job_id}\n")
            f.write(f"Timestamp: {timestamp}\n")
            f.write(f"Agents: {num_agents}\n")
            f.write(f"Traitors: {traitors}\n")
            f.write(f"Shots: {shots}\n\n")
            f.write("Measurement Outcomes:\n")
            for outcome, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
                f.write(f"  {outcome}: {count}\n")
            f.write(f"\nDetected Traitors: {analysis['detected']}\n")
            f.write(f"Expected Traitors: {analysis['expected']}\n")
            f.write(f"Detection Status: {'CORRECT' if analysis['correct'] else 'INCORRECT'}\n")
        
        print(f"\n💾 Results saved: {filename}")
        
        return counts, transpiled, analysis


# ============= MAIN EXECUTION =============

if __name__ == "__main__":
    print("=" * 70)
    print("QUANTUM BYZANTINE CONSENSUS - IBM HARDWARE DEMO")
    print("=" * 70)
    
    protocol = IBMByzantineHardware()
    
    # Show available backends
    protocol.list_backends()
    
    # STEP 1: Test on simulator
    print("\n" + "=" * 70)
    print("STEP 1: SIMULATOR TEST")
    print("=" * 70)
    
    sim_counts, sim_circuit, sim_analysis = protocol.run_on_simulator(
        num_agents=3,
        traitors=[2],
        shots=1024
    )
    
    # STEP 2: Offer hardware run
    print("\n" + "=" * 70)
    print("STEP 2: REAL HARDWARE")
    print("=" * 70)
    
    print("\n⚛️  Ready to run on REAL quantum hardware!")
    print("\nFree tier allocation: ~10 minutes/month")
    print("This job will use: ~1-2 minutes")
    print("\nNote: Queue times vary (could be 10 mins to 2 hours)")
    
    proceed = input("\nProceed with hardware run? (yes/no): ")
    
    if proceed.lower() == 'yes':
        print("\n🚀 Launching on quantum hardware...")
        
        hw_counts, hw_circuit, hw_analysis = protocol.run_on_hardware(
            num_agents=3,
            traitors=[2],
            shots=1024,
            backend_name='ibm_torino'  # Empty queue!
        )
        
        if hw_counts is not None:
            # Create comparison visualization
            print("\n" + "=" * 70)
            print("CREATING COMPARISON GRAPH")
            print("=" * 70)
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
            
            # Simulator results
            ax1.bar(sim_counts.keys(), sim_counts.values(), 
                   color='steelblue', edgecolor='black', linewidth=1.5)
            ax1.set_title('Local Simulator\n(Perfect Quantum System)', 
                         fontweight='bold', fontsize=13)
            ax1.set_xlabel('Measurement Outcome', fontsize=11)
            ax1.set_ylabel('Frequency (out of 1024)', fontsize=11)
            ax1.tick_params(axis='x', rotation=45)
            ax1.grid(axis='y', alpha=0.3)
            
            # Hardware results
            ax2.bar(hw_counts.keys(), hw_counts.values(), 
                   color='coral', edgecolor='black', linewidth=1.5)
            ax2.set_title(f'IBM Quantum Hardware\n({hw_circuit.num_qubits if hw_circuit else 133}-Qubit Processor)', 
                         fontweight='bold', fontsize=13)
            ax2.set_xlabel('Measurement Outcome', fontsize=11)
            ax2.set_ylabel('Frequency (out of 1024)', fontsize=11)
            ax2.tick_params(axis='x', rotation=45)
            ax2.grid(axis='y', alpha=0.3)
            
            plt.suptitle('Byzantine Consensus: Simulator vs Real Hardware', 
                        fontsize=16, fontweight='bold', y=1.02)
            plt.tight_layout()
            
            # Save
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'results/hardware_comparison_{timestamp}.png'
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"✅ Comparison saved: {filename}")
            
            plt.show()
            
            print("\n" + "=" * 70)
            print("🎉 COMPLETE! YOU JUST RAN ON A REAL QUANTUM COMPUTER!")
            print("=" * 70)
            print("\nNext steps:")
            print("1. Upload results to GitHub")
            print("2. Add to your resume/LinkedIn")
            print("3. Apply to Max Planck, Bosch, Fraunhofer")
    else:
        print("\n⏭️  Skipping hardware run.")
        print("You can run it anytime by executing this script again.")
        print("\nTip: Check https://quantum.ibm.com/services for current queue status")
        print("\nSimulator test complete! ✓")