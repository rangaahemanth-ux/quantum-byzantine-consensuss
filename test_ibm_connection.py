"""
Test IBM Quantum Connection
Verifies API token and shows available quantum computers
"""

from qiskit_ibm_runtime import QiskitRuntimeService
from ibm_config import IBM_TOKEN

print("=" * 60)
print("CONNECTING TO IBM QUANTUM")
print("=" * 60)

try:
    # Save credentials (only need to do this once)
    QiskitRuntimeService.save_account(
        channel="ibm_quantum_platform",
        token=IBM_TOKEN,
        overwrite=True
    )
    print("✓ Credentials saved!")
    
    # Connect to service
    service = QiskitRuntimeService(channel="ibm_quantum_platform")
    print("✓ Connected to IBM Quantum!")
    
    # List available backends
    print("\n" + "=" * 60)
    print("AVAILABLE QUANTUM COMPUTERS:")
    print("=" * 60)
    
    backends = service.backends()
    
    real_hardware = []
    simulators = []
    
    for backend in backends:
        status = backend.status()
        if 'simulator' in backend.name.lower():
            simulators.append(backend)
        else:
            real_hardware.append(backend)
    
    print("\n🖥️  SIMULATORS (Free, unlimited):")
    for backend in simulators:
        status = backend.status()
        print(f"  • {backend.name}")
        print(f"    Qubits: {backend.num_qubits}")
        print(f"    Status: {'✓ ONLINE' if status.operational else '✗ OFFLINE'}")
    
    print("\n⚛️  REAL QUANTUM HARDWARE:")
    for backend in real_hardware:
        status = backend.status()
        print(f"\n  • {backend.name}")
        print(f"    Qubits: {backend.num_qubits}")
        print(f"    Status: {'✓ ONLINE' if status.operational else '✗ OFFLINE'}")
        if status.operational:
            print(f"    Queue: {status.pending_jobs} jobs waiting")
    
    print("\n" + "=" * 60)
    print("✅ CONNECTION SUCCESSFUL!")
    print("=" * 60)
    print("\nYou have access to:")
    print(f"  • {len(simulators)} simulators")
    print(f"  • {len(real_hardware)} quantum computers")
    print("\nNext step: Run ibm_hardware_demo.py")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n🔧 Troubleshooting:")
    print("1. Check your API token in ibm_config.py")
    print("2. Make sure you're connected to internet")
    print("3. Verify your IBM Quantum account is active")
    print("4. Try running: pip install qiskit-ibm-runtime --upgrade")