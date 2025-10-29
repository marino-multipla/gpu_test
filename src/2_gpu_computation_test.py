import torch
import time

# Create large tensors on GPU
a = torch.randn(10000, 10000, device='cuda')
b = torch.randn(10000, 10000, device='cuda')

# Measure computation time
start = time.time()
c = torch.mm(a, b)  # matrix multiplication on GPU
torch.cuda.synchronize()
print("GPU computation time:", time.time() - start, "seconds")

# Move result to CPU and compute something simple
mean_val = c.mean().item()
print("Mean value of result:", mean_val)
