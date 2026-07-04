import matplotlib.pyplot as plt
import numpy as np
import torch

def create_gt_mask(shape):
        # same for all pairs
    h, w = shape
    y = np.arange(h, dtype=np.float32) - (h-1) / 2.
    x = np.arange(w, dtype=np.float32) - (w-1) / 2.
    y, x = np.meshgrid(y, x)
    dist = np.sqrt(x**2 + y**2)
    mask = np.zeros((h, w))
        # 在原图中中心距离小于radius视为正样本
    mask[dist <= 16 / 8] = 1
    mask = mask[np.newaxis, :, :]
    weights = np.ones_like(mask)
        # 正样本权重 0.5/sum(正样本数量)
    weights[mask == 1] = 0.5 / np.sum(mask == 1)
    weights[mask == 0] = 0.5 / np.sum(mask == 0)
    plt.figure('compare')
    plt.subplot(121)
    plt.imshow(np.squeeze(weights))
    weights = torch.from_numpy(weights)
    weights = torch.unsqueeze(weights,0)
    # weights = torch.nn.functional.interpolate(weights, size=34, scale_factor=None, mode='linear', align_corners=True)
    weights = torch.nn.functional.upsample_bilinear(weights, size=([34,68]), scale_factor=None)

    plt.subplot(122)
    plt.imshow(np.squeeze(weights))
    plt.show()

create_gt_mask((17,17))

torch.nn.functional.interpolate(input, size=None, scale_factor=None, mode='nearest', align_corners=None)