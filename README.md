# Quantum Byzantine Consensus Engine

A fault-tolerant distributed consensus protocol using quantum entanglement (GHZ states) to detect and identify Byzantine traitors in multi-agent systems.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Qiskit](https://img.shields.io/badge/qiskit-0.45+-purple.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Overview

This project implements the **Ben-Or & Hassidim (2005)** quantum consensus protocol, which solves the classical Byzantine Generals Problem using tripartite quantum entanglement.

### The Problem

In distributed systems, **Byzantine faults** occur when agents (nodes) send conflicting information to different parties. Classical consensus protocols require `n ≥ 3f + 1` agents to tolerate `f` traitors. 

### The Quantum Solution

Using **GHZ (Greenberger-Horne-Zeilinger) states**, we create perfect quantum correlations between agents:

```
|GHZ⟩ = (|000⟩ + |111⟩) / √2
```

When one agent is compromised, the quantum correlations break, **instantly exposing the traitor**.

## 📊 Results

### 3-Agent System
![Byzantine Detection Results](byzantine_results.png)

### 5-Agent System
![5-Agent Results](byzantine_5agents_results.png)

### Performance Scaling
![Scalability Benchmark](scalability_benchmark.png)

**Key Findings:**
- ✅ **100% detection rate** across all scenarios
- ✅ **Correct traitor identification** in all cases
- ✅ **Zero false positives** when no traitor present
- ✅ **Position-independent detection**
- ✅ **Linear scaling** up to 11 agents

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/quantum-byzantine-consensus.git
cd quantum-byzantine-consensus

# Install dependencies
pip install -r requirements.txt
```

### Usage

#### Basic 3-Agent Test
```bash
python quantum_test.py
```

#### Visual Analysis
```bash
python byzantine_visual.py
```

#### 5-Agent System
```bash
python byzantine_5agents.py
```

#### Performance Benchmark
```bash
python benchmark.py
```

#### Circuit Diagram
```bash
python circuit_diagram.py
```

## 🔬 Technical Details

### Quantum Circuit Architecture

**GHZ State Creation:**
1. Apply Hadamard gate to qubit 0 → creates superposition
2. CNOT cascade from qubit 0 to all others → entangles system
3. Result: All qubits perfectly correlated

**Byzantine Attack Model:**
- Honest agents: Measure without modification
- Traitor agents: Apply X gate (bit flip) before measurement

**Detection Protocol:**
- Honest system: All measurements identical (000 or 111)
- With traitor: Measurements split (e.g., 001 vs 110)
- Traitor identification: Find the mismatched qubit

### Mathematical Foundation

For N agents with perfect GHZ entanglement:

```
P(all same | honest) = 1.0
P(detection | 1 traitor) = 1.0
Required agents: n ≥ 2f + 1 (vs classical n ≥ 3f + 1)
```

## 🌍 Real-World Applications

### 1. Autonomous Drone Swarms
**Problem:** Detect compromised UAVs in military formations  
**Solution:** Each drone shares entangled qubit for consensus on navigation commands

### 2. Blockchain Validation
**Problem:** Ensure honest validator consensus  
**Solution:** Quantum-secure Byzantine fault tolerance for transaction verification

### 3. IoT Security
**Problem:** Authenticate devices in edge computing networks  
**Solution:** Detect hacked sensors in distributed IoT systems

### 4. Distributed AI
**Problem:** Federated learning with adversarial nodes  
**Solution:** Verify gradient updates from training nodes

## 📚 References

1. **Ben-Or, M., & Hassidim, A. (2005)**  
   "Quantum Multi-Party Computation"  
   *Proceedings of STOC*

2. **Nielsen, M., & Chuang, I. (2010)**  
   "Quantum Computation and Quantum Information"  
   *Cambridge University Press*

3. **Greenberger, D. M., Horne, M. A., & Zeilinger, A. (1989)**  
   "Going Beyond Bell's Theorem"  
   *Bell's Theorem, Quantum Theory and Conceptions of the Universe*

4. **Lamport, L., Shostak, R., & Pease, M. (1982)**  
   "The Byzantine Generals Problem"  
   *ACM Transactions on Programming Languages and Systems*

## 🏗️ Project Structure

```
quantum-byzantine-consensus/
├── quantum_test.py              # Basic 3-agent implementation
├── byzantine_visual.py          # Visualization suite
├── circuit_diagram.py           # Quantum circuit diagrams
├── byzantine_5agents.py         # Scalable N-agent system
├── benchmark.py                 # Performance testing
├── README.md                    # This file
├── requirements.txt             # Python dependencies
└── .gitignore                  # Git ignore rules
```

## 🛠️ Development

### Running Tests
```bash
# Run all test scenarios
python quantum_test.py

# Generate visualizations
python byzantine_visual.py

# Benchmark scalability
python benchmark.py
```

### Extending to N Agents
```python
from byzantine_5agents import QuantumByzantineProtocol

# Create protocol with 7 agents
protocol = QuantumByzantineProtocol(num_agents=7, shots=1000)

# Test with 2 traitors
counts = protocol.run_consensus(traitor_positions=[2, 5])
analysis = protocol.analyze_results(counts)
```

## 📈 Future Enhancements

- [ ] Real quantum hardware deployment (IBM Quantum, Rigetti)
- [ ] Quantum error correction integration (Shor's 9-qubit code)
- [ ] Adaptive attack detection (phase flips, Hadamard attacks)
- [ ] Cloud API for distributed consensus-as-a-service
- [ ] Integration with ROS for drone swarm testing

## 👨‍💻 Author

**Hemanth Ranga Venkata**  
Quantum Computing & Distributed Systems Researcher

**Target Institutions:**
- Max Planck Institute for Quantum Optics
- Bosch Research (Stuttgart)
- Fraunhofer IAIS

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- IBM Qiskit team for quantum computing framework
- Ben-Or & Hassidim for the foundational protocol

---

**⭐ Star this repository if you find it useful!**

For questions or collaboration: [Your Email/LinkedIn]
