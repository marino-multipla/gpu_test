import torch
import matplotlib.pyplot as plt

# Generate some data on GPU
x = torch.linspace(-3, 3, 500, device='cuda')
y = torch.linspace(-3, 3, 500, device='cuda')
X, Y = torch.meshgrid(x, y)
Z = torch.sin(torch.sqrt(X**2 + Y**2))

# Move to CPU for visualization
Z_cpu = Z.cpu()

plt.imshow(Z_cpu, cmap='viridis')
plt.title("GPU-computed sine wave pattern")
plt.colorbar()
plt.show()
