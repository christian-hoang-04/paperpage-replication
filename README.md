# PaperMage Replication

A clean replication and customized environment repository for the **PaperMage** ecosystem. This project includes stability patches for layout analysis, particularly fixing missing legacy model checkpoints by routing lookups through Hugging Face via an optimized backend wrapper.

---

## 🚀 Getting Started

Follow these steps to set up the environment and run the replication playground script.

### Prerequisites
Make sure you have [Anaconda](https://www.anaconda.com/) or [Miniconda](https://docs.anaconda.com/miniconda/) installed on your machine.

### Installation Steps

#### Step 1: Create a Dedicated Conda Environment
```bash
conda create -n papermage python==3.11.15 -y
```

#### Step 2: Activate the Environment
```bash
conda activate papermage
```

#### Step 3: Install Required Dependencies

```bash
pip install custom-layoutparser==0.2.0
pip install -r requirements.txt --no-deps
```

#### Step 4: Run the Playground Script

```bash
python playground.py
```

Check the result as json file in filename.json. 