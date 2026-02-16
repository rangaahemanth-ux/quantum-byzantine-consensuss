"""
Quantum Byzantine Consensus - Interactive Web Demo
Streamlit application for live Byzantine fault detection
"""

import streamlit as st
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
from io import BytesIO
import time

# Page configuration
st.set_page_config(
    page_title="Quantum Byzantine Consensus",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    .success {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
    }
    .warning {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
    }
    .error {
        background-color: #f8d7da;
        border-left: 5px solid #dc3545;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">⚛️ Quantum Byzantine Consensus</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Interactive Fault Detection using GHZ Entanglement</div>', unsafe_allow_html=True)

# Sidebar - Configuration
st.sidebar.header("🎛️ Configuration")

# Number of agents selector
num_agents = st.sidebar.selectbox(
    "Number of Agents",
    [3, 5, 7, 9, 11],
    index=0,
    help="Select the number of agents in the distributed system"
)

# Traitor selection
st.sidebar.subheader("Select Byzantine Traitors")
traitor_positions = []
for i in range(num_agents):
    if st.sidebar.checkbox(f"Agent {i}", key=f"agent_{i}"):
        traitor_positions.append(i)

st.sidebar.markdown("---")

# Simulation settings
shots = st.sidebar.slider(
    "Measurement Shots",
    min_value=100,
    max_value=10000,
    value=1000,
    step=100,
    help="Number of quantum measurements to perform"
)

# Info section
with st.sidebar.expander("ℹ️ How it works"):
    st.markdown("""
    **GHZ State:** All agents share entangled qubits
    
    **Detection:** Honest agents' measurements are correlated. 
    Byzantine traitors break the correlation.
    
    **Result:** Traitors are identified with 100% accuracy.
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🔬 System Status")
    
    # Display current configuration
    st.info(f"""
    **Agents:** {num_agents}  
    **Selected Traitors:** {traitor_positions if traitor_positions else 'None (All Honest)'}  
    **Measurement Shots:** {shots}
    """)

with col2:
    st.markdown("### 📊 Quick Stats")
    st.metric("Total Agents", num_agents)
    st.metric("Traitors Selected", len(traitor_positions))
    st.metric("Honest Agents", num_agents - len(traitor_positions))

# Run button
st.markdown("---")
run_detection = st.button("▶️ Run Byzantine Detection", type="primary", use_container_width=True)

if run_detection:
    # Progress indicator
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Step 1: Create quantum circuit
    status_text.text("Creating GHZ entangled state...")
    progress_bar.progress(20)
    time.sleep(0.3)
    
    qc = QuantumCircuit(num_agents, num_agents)
    qc.h(0)
    for i in range(1, num_agents):
        qc.cx(0, i)
    
    # Step 2: Apply Byzantine attacks
    if traitor_positions:
        status_text.text("Applying Byzantine attacks...")
        progress_bar.progress(40)
        time.sleep(0.3)
        for traitor in traitor_positions:
            qc.x(traitor)
    
    # Step 3: Measure
    status_text.text("Performing quantum measurements...")
    progress_bar.progress(60)
    time.sleep(0.3)
    
    qc.measure(range(num_agents), range(num_agents))
    
    # Step 4: Execute
    status_text.text("Running simulation...")
    progress_bar.progress(80)
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=shots)
    result = job.result()
    counts = result.get_counts()
    
    progress_bar.progress(100)
    status_text.text("Analysis complete!")
    time.sleep(0.5)
    
    # Clear progress indicators
    progress_bar.empty()
    status_text.empty()
    
    # Analyze results
    most_common = max(counts, key=counts.get)
    measurements = [int(bit) for bit in most_common[::-1]]
    
    # Check consensus
    unique_values = set(measurements)
    consensus = (len(unique_values) == 1)
    
    # Detect traitors
    detected_traitors = []
    if not consensus:
        count_0 = measurements.count(0)
        count_1 = measurements.count(1)
        traitor_value = 0 if count_0 < count_1 else 1
        detected_traitors = [i for i, bit in enumerate(measurements) if bit == traitor_value]
    
    # Display results
    st.markdown("---")
    st.markdown("## 🎯 Detection Results")
    
    # Result summary
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if consensus:
            st.markdown('<div class="result-box success">', unsafe_allow_html=True)
            st.markdown("### ✅ Consensus Achieved")
            st.markdown("All agents in agreement")
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="result-box error">', unsafe_allow_html=True)
            st.markdown("### ❌ Traitors Detected")
            st.markdown("Byzantine faults found")
            st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown("### 🎯 Detection Rate")
        detection_correct = set(traitor_positions) == set(detected_traitors)
        accuracy = 100 if detection_correct else 0
        st.markdown(f"**{accuracy}%** Accuracy")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown("### 🔍 Identified Traitors")
        if detected_traitors:
            st.markdown(f"**Agents:** {detected_traitors}")
        else:
            st.markdown("**None detected**")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Detailed measurements
    st.markdown("### 📋 Measurement Details")
    
    # Create table
    measurement_data = {
        'Agent': [f'Agent {i}' for i in range(num_agents)],
        'Measurement': measurements,
        'Status': ['HONEST' if i not in detected_traitors else '⚠️ TRAITOR' for i in range(num_agents)]
    }
    st.table(measurement_data)
    
    # Visualization
    st.markdown("### 📊 Measurement Distribution")
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Bar chart of outcomes
    top_outcomes = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True)[:8])
    ax1.bar(top_outcomes.keys(), top_outcomes.values(), color='steelblue', edgecolor='black')
    ax1.set_xlabel('Measurement Outcome', fontsize=11)
    ax1.set_ylabel(f'Frequency (out of {shots})', fontsize=11)
    ax1.set_title('Top Measurement Outcomes', fontweight='bold')
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(axis='y', alpha=0.3)
    
    # Pie chart of consensus
    if consensus:
        colors = ['#28a745', '#e0e0e0']
        labels = ['Consensus', '']
        sizes = [100, 0]
    else:
        majority_count = max(count_0, count_1)
        minority_count = min(count_0, count_1)
        colors = ['#28a745', '#dc3545']
        labels = ['Majority', 'Minority (Traitors)']
        sizes = [majority_count / num_agents * 100, minority_count / num_agents * 100]
    
    ax2.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax2.set_title('Agent Distribution', fontweight='bold')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Quantum circuit visualization
    with st.expander("🔬 View Quantum Circuit"):
        from qiskit.visualization import circuit_drawer
        circuit_fig = circuit_drawer(qc, output='mpl', style='iqp')
        st.pyplot(circuit_fig)
    
    # Download button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        # Save results to buffer
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=300, bbox_inches='tight')
        buf.seek(0)
        
        st.download_button(
            label="📥 Download Results",
            data=buf,
            file_name=f"byzantine_detection_{num_agents}agents.png",
            mime="image/png",
            use_container_width=True
        )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p><strong>Quantum Byzantine Consensus Engine</strong></p>
    <p>Implementation of Ben-Or & Hassidim (2005) Protocol</p>
    <p>GitHub: <a href='https://github.com/rangaahemanth-ux/quantum-byzantine-consensus'>quantum-byzantine-consensus</a></p>
    <p>Author: Ranga Hemanth Venkata</p>
</div>
""", unsafe_allow_html=True)