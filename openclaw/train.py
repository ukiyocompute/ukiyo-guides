"""Run only on the authorized GPU. Synthetic samples, no downloads or saved data."""
import json
import time
import torch

if not torch.cuda.is_available() or torch.cuda.device_count() != 1:
    raise RuntimeError("Expected one CUDA device")
gpu = torch.cuda.get_device_name(0)
if "RTX 5090" not in gpu:
    raise RuntimeError(gpu)
torch.manual_seed(5090)
x = torch.randn(4096, 128, device="cuda")
y = x @ torch.randn(128, 16, device="cuda")
model = torch.nn.Linear(128, 16, device="cuda")
opt = torch.optim.SGD(model.parameters(), lr=0.5)
def loss():
    return (model(x) - y).square().mean()

initial = loss().item()
start = time.monotonic()
steps = 0
while time.monotonic() - start < 45:
    for _ in range(64):
        opt.zero_grad(set_to_none=True)
        loss().backward()
        opt.step()
        steps += 1
    torch.cuda.synchronize()
final = loss().item()
print(json.dumps(dict(gpu=gpu, device=str(x.device), seconds=time.monotonic()-start,
                      steps=steps, initial_mse=initial, final_mse=final)))
if not (steps and 0 <= final < initial * 0.1):
    raise RuntimeError("Training failed the loss threshold")
