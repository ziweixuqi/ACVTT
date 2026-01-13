import os
import json
import random

data_dir = "datasets/MSD/Task09_Spleen/processed"

# 获取所有 spleen_* 目录（排除 thumbnail）
cases = [d for d in os.listdir(data_dir) 
         if os.path.isdir(os.path.join(data_dir, d)) and d.startswith('spleen_')]

# 按数字排序
cases.sort(key=lambda x: int(x.split('_')[1]) if '_' in x else 999)

print(f"找到 {len(cases)} 个 spleen 病例")
print(f"前5个: {cases[:5]}")
print(f"最后5个: {cases[-5:]}")

# 固定划分（63个病例）
# 训练集: 前44个，验证集: 中间9个，测试集: 最后10个
splits = {
    "train": cases[:44],
    "val": cases[44:53],
    "test": cases[53:]
}

print(f"\n划分结果:")
print(f"训练集: {len(splits['train'])} 个病例")
print(f"验证集: {len(splits['val'])} 个病例")  
print(f"测试集: {len(splits['test'])} 个病例")

# 保存
with open("msd_spleen_splits_fixed.json", "w") as f:
    json.dump(splits, f, indent=2)

print(f"\n分割文件已保存: msd_spleen_splits_fixed.json")

# 验证
print("\n验证文件存在性:")
for case in splits["train"][:3]:
    img_path = os.path.join(data_dir, case, "imaging_lmm.npy")
    exists = os.path.exists(img_path)
    print(f"  {case}/imaging_lmm.npy: {'✅ 存在' if exists else '❌ 不存在'}")
