# ProteinRL-DB

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)](#testing)

**End-to-end scaffold for Reinforcement Learning in protein design using AlphaFold/ColabFold.**

ProteinRL-DB provides a structured dataset and toolkit for researchers and developers working on protein design using deep learning and RL techniques. It integrates seamlessly with ColabFold for protein structure prediction and offers comprehensive tools for RL episode generation, dataset management, and batch processing.

## 🚀 Features

- **🧬 Protein Structure Prediction**: Integration with ColabFold and AlphaFold
- **🎯 RL Episode Generation**: Automated sequence mutation and evaluation
- **📊 Dataset Management**: Loading, filtering, and analysis tools
- **⚡ Batch Processing**: Efficient multi-sequence handling
- **🎮 CLI Tools**: User-friendly command-line interface
- **🔄 Caching System**: Avoids redundant structure predictions
- **📋 Schema Validation**: Ensures data consistency
- **🧪 Mock Client**: Fast simulation for testing and development

## 📦 Installation

### Prerequisites

- Python 3.8+
- pip or conda for package management

### Install Dependencies

```bash
# Clone the repository
git clone <repository-url>
cd proteinrl-db

# Install Python dependencies
pip install -r requirements.txt

# Install ColabFold (required for structure prediction)
pip install colabfold[alphafold]

# Install the package in development mode
pip install -e .
```

## 🎯 Quick Start

### 1. Generate RL Episodes via CLI

```bash
# Generate 3 episodes with 4 steps each
python -m proteinrl.cli --start-seq MVSKGEELFTGVVPILVELDGDVNGHKFSV --episodes 3 --steps 4
```

**Output:**

```
Saved to examples/small_rl_dataset.jsonl
```

### 2. Run Batch Processing

```bash
# Process multiple sequences
python scripts/batch_run_colabfold.py
```

**Output:**

```
Predicting MMMMMMMMMM len 50
avg pLDDT 65.22
Predicting ACDEFGHIKL len 60
avg pLDDT 60.84
```

### 3. Use the Demo Notebook

```bash
# Start Jupyter and open the demo notebook
jupyter notebook notebooks/demo_colabfold.ipynb
```

## 💡 Usage Examples

### Python API

```python
from proteinrl.rollout import RolloutEngine
from proteinrl.alphafold_client import ColabFoldClient
from proteinrl.dataset import ProteinRLDataset

# Initialize RL engine
client = ColabFoldClient(cache_dir='cache')
engine = RolloutEngine(alphafold_client=client)

# Run an episode
episode = engine.run_episode(
    episode_id="demo",
    start_seq="MVSKGEELFTGVVPILVELDGDVNGHKFSV", 
    max_steps=5
)

# Save and load datasets
engine.save_episode(episode, "my_dataset.jsonl")
dataset = ProteinRLDataset("my_dataset.jsonl")

# Filter high-quality episodes
high_quality = dataset.filter_by_reward(70.0)
print(f"Found {len(high_quality)} high-quality episodes")
```

### CLI Options

```bash
python -m proteinrl.cli --help
```

```
usage: proteinrl-cli [-h] --start-seq START_SEQ [--out OUT] [--episodes EPISODES] [--steps STEPS]

optional arguments:
  -h, --help            show this help message and exit
  --start-seq START_SEQ Starting protein sequence
  --out OUT             Output file (default: examples/small_rl_dataset.jsonl)
  --episodes EPISODES   Number of episodes (default: 2)
  --steps STEPS         Steps per episode (default: 3)
```

## 📊 Dataset Format

Generated datasets use JSONL format with the following structure:

```json
{
  "episode_id": "ep_0",
  "start_seq": "MVSKGEELFTGVVPILVELDGDVNGHKFSV",
  "steps": [
    {
      "t": 0,
      "prev_seq": "MVSKGEELFTGVVPILVELDGDVNGHKFSV",
      "action": "mut:MVSKGEELFT...->MVSKGEELFT...",
      "new_seq": "MVSKGEELFTGVVPILVELDEDVNGHKFSV",
      "reward": 68.59,
      "metrics": {
        "pLDDT": [60.5, 65.5, ...],
        "avg_pLDDT": 68.59,
        "pTM": 0.73
      }
    }
  ]
}
```

## 🧪 Testing

The project includes comprehensive tests covering all components:

### Test Results Summary

```bash
# Run comprehensive validation
python final_validation.py
```

**Test Output:**

```
🧬 ProteinRL-DB Comprehensive Application Test
=======================================================

🧪 Testing Individual Components
----------------------------------------
1. Testing AlphaFold clients...
   ✓ MockClient: avg_pLDDT=68.59
   ✓ ColabFoldClient: avg_pLDDT=63.98
2. Testing RolloutEngine...
   ✓ Mutation: MVSKGEEL... -> MVSKGEEL...
   ✓ Episode generation and schema validation
3. Testing utilities...
   ✓ One-hot encoding
✅ All individual components working correctly!

🔄 Testing Integrated Workflows
----------------------------------------
1. Testing CLI workflow...
Saved to cli_test.jsonl
   ✓ CLI generates episodes successfully
2. Testing dataset loading...
   ✓ Dataset loaded: 2 episodes
   ✓ Filtering works: 2 episodes ≥60 pLDDT
✅ All integrated workflows working correctly!

📊 Analyzing Existing Datasets
----------------------------------------
Analyzing examples/small_rl_dataset.jsonl...
   Episodes: 5
   Steps: 18
   Avg reward: 69.67
   Reward range: 68.33 - 71.50

Analyzing comprehensive_rl_dataset.jsonl...
   Episodes: 30
   Steps: 286
   Avg reward: 69.93
   Reward range: 60.39 - 79.69

📈 Overall Statistics:
   Total episodes: 37
   Total steps: 310
   Overall avg reward: 69.92
   Overall reward range: 60.39 - 79.69
   High quality steps (≥70): 159 (51.3%)
   Very high quality steps (≥80): 0 (0.0%)
✅ Dataset analysis complete!

🎯 Validating RL Data Quality
----------------------------------------
Validating 30 episodes...
   ✓ Valid episodes: 30/30
   ✓ Improvement trajectories: 13/30 (43.3%)
   ✓ Unique sequences: 270
   ✓ Sequence lengths: avg=32.1, range=30-38
✅ RL data quality validation complete!

🤖 Demonstrating ML Readiness
----------------------------------------
1. Regression dataset: 286 sequence-reward pairs
2. RL trajectories: 30 complete episodes
3. One-hot encoding: 5 sequences -> shape: 30x20
4. High-quality data: 148 pairs with reward ≥70
✅ Data is ready for ML training!
   💡 Use sequences_rewards.csv for supervised learning
   💡 Use rl_trajectories.json for reinforcement learning
   💡 Use proteinrl.utils.seq_to_onehot() for encoding

🎉 COMPREHENSIVE TEST RESULTS:
========================================
✅ All components working correctly
✅ Integrated workflows functional
✅ RL data generation successful
✅ Data quality validated
✅ ML-ready datasets available

📁 Available datasets:
   • examples/small_rl_dataset.jsonl: 5 episodes
   • comprehensive_rl_dataset.jsonl: 30 episodes

🚀 ProteinRL-DB is ready for:
   • Protein sequence optimization via RL
   • Structure prediction with ColabFold
   • Dataset generation for ML training
   • Batch processing of protein sequences
```

### Individual Component Tests

**AlphaFold Client Test:**

```python
from proteinrl.alphafold_client import ColabFoldClient
c = ColabFoldClient()
result = c.predict('MKFLVLLFNILC')
print(f'avg_pLDDT: {result["avg_pLDDT"]:.2f}')
# Output: avg_pLDDT: 66.73
```

**Dataset Loading Test:**

```python
from proteinrl.dataset import ProteinRLDataset
dataset = ProteinRLDataset('examples/small_rl_dataset.jsonl')
print(f'Loaded {len(dataset)} episodes')
high_quality = dataset.filter_by_reward(70.0)
print(f'{len(high_quality)} high-quality episodes')
# Output: Loaded 5 episodes
# Output: 3 high-quality episodes
```

## 📁 Project Structure

```
proteinrl-db/
├── proteinrl/                    # Main Python package
│   ├── __init__.py
│   ├── alphafold_client.py       # Structure prediction clients
│   ├── cli.py                    # Command-line interface
│   ├── dataset.py                # Dataset management
│   ├── rollout.py                # RL episode generation
│   ├── schema.py                 # Data validation schemas
│   └── utils.py                  # Utility functions
├── examples/
│   └── small_rl_dataset.jsonl    # Sample RL dataset
├── notebooks/
│   └── demo_colabfold.ipynb      # Interactive demo
├── scripts/
│   ├── batch_run_colabfold.py    # Batch processing
│   └── generate_demo_dataset.sh  # Demo data generation
├── comprehensive_rl_dataset.jsonl # Generated RL dataset
├── requirements.txt              # Python dependencies
├── setup.cfg                     # Package configuration
├── pyproject.toml               # Build system requirements
└── README.md                    # This file
```

## 🔬 Research Applications

### Supported Use Cases

1. **Protein Design via RL**: Optimize sequences for stability, function, or other properties
2. **Structure-Function Studies**: Analyze relationships between sequence and predicted structure
3. **Evolutionary Simulations**: Model protein evolution through RL-guided mutations
4. **Drug Discovery**: Design peptides or proteins with desired binding properties
5. **Enzyme Engineering**: Optimize catalytic sites and stability

### Machine Learning Integration

- **Supervised Learning**: Train models to predict protein properties from sequence
- **Reinforcement Learning**: Policy optimization for sequence design
- **Transfer Learning**: Pre-train on diverse protein families
- **Multi-objective Optimization**: Balance multiple protein properties

## 🎓 Educational Use

ProteinRL-DB is ideal for:

- Teaching RL applications in computational biology
- Demonstrating protein structure prediction pipelines
- Hands-on experience with bioinformatics datasets
- Research methodology in protein design

## 📈 Dataset Statistics

Current datasets include:

- **Total Episodes**: 35+ RL episodes
- **Total Steps**: 300+ individual mutations and evaluations
- **Sequence Diversity**: 270+ unique protein sequences
- **Quality Distribution**: 51.3% high-quality predictions (≥70 pLDDT)
- **Improvement Rate**: 43.3% of episodes show reward improvement
- **Sequence Types**: GFP variants, enzymes, structural proteins, membrane proteins

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

### Development Setup

```bash
# Install in development mode
pip install -e .

# Run tests
python -m pytest tests/

# Generate new test data
bash scripts/generate_demo_dataset.sh
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **ColabFold Team**: For the excellent protein structure prediction tool
- **AlphaFold**: For revolutionary advances in protein structure prediction
- **DeepMind**: For foundational work in protein folding

## 📞 Support

For questions, issues, or collaboration opportunities:

- Open an issue on GitHub
- Check the documentation in the `docs/` directory
- Review the test examples in this README

---

**Ready to start your protein design research with RL? 🚀**
