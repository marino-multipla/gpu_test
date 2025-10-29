# GPU TEST
## 🧩 Step 1: Create and activate a Conda environment
```
conda create -n torch113 python=3.8 -y
conda activate torch113
```

## ⚙️ Step 2: Install PyTorch with CUDA 11.3
```
pip install torch==1.10.0+cu113 torchvision==0.11.1+cu113 torchaudio==0.10.0+cu113 -f https://download.pytorch.org/whl/cu113/torch_stable.html
pip install matplotlib
```

## 🔍 Step 3: Verify GPU is recognized
```
python 1_gpu_recognize_test.py
```

Expected output (example):

```
PyTorch version: 1.10.0+cu113
CUDA available: True
CUDA version: 11.3
Device name: NVIDIA GeForce RTX 3060
```
## 🧮 Step 4: Run a simple GPU computation test
```
python 2_gpu_computation_test.py
```

## 📊 Step 5: Visualize a simple GPU tensor
```
python 3_gpu_visualize_tensor.py
```
