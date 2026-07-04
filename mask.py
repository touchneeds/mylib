
import torch
import numpy as np
import torch.nn.functional as F
from torch import feature_alpha_dropout, nn

import matplotlib.pyplot as plt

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
        mask = np.repeat(mask, 16, axis=0)[:, np.newaxis, :, :]
        plt.imshow(mask.astype(np.float32)[1,0,:,:])
        plt.show()

create_gt_mask((17, 17))