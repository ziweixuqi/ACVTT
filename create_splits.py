import os
import json
import random
from pathlib import Path

# 设置路径
base_dir = Path(__file__).parent
data_dir = base_dir / "datasets" / "MSD" / "Task09_Spleen" / "processed"

# 获取所有病例并按数字排序
cases = []
for d in data_dir.iterdir():
    if d.is_dir():
        cases.append(d.name)

# 提取数字用于排序
def get_case_number(name):
    try:
        if '_' in name:
            return int(name.split('_')[-1])
        elif name.startswith('case'):
            return int(name[4:])
        else:
            return int(name)
    except:
        return 999999

cases.sort(key=get_case_number)

print(f"找到 {len(cases)} 个病例")

# 推荐划分方案：63个病例
# 训练集: 44个 (70%)，验证集: 9个 (14%)，测试集: 10个 (16%)
train_cases = cases[:44]    # 前44个作为训练集
val_cases = cases[44:53]    # 接下来9个作为验证集  
test_cases = cases[53:]     # 最后10个作为测试集

splits = {
    "train": train_cases,
    "val": val_cases,
    "test": test_cases
}

# 显示统计信息
print("\n数据划分统计:")
print(f"训练集: {len(train_cases)} 个病例 ({(len(train_cases)/len(cases))*100:.1f}%)")
print(f"验证集: {len(val_cases)} 个病例 ({(len(val_cases)/len(cases))*100:.1f}%)")
print(f"测试集: {len(test_cases)} 个病例 ({(len(test_cases)/len(cases))*100:.1f}%)")

# 保存为JSON文件
output_file = base_dir / "msd_spleen_splits.json"
with open(output_file, 'w') as f:
    json.dump(splits, f, indent=2)

print(f"\n分割文件已保存到: {output_file}")

# 生成一个简单的验证脚本
print("\n验证脚本:")
print(f"""
import json
splits = json.load(open('{output_file.name}', 'r'))
total = sum(len(v) for v in splits.values())
print(f"总病例数: {{total}}")
print(f"训练集: {{len(splits['train'])}}")
print(f"验证集: {{len(splits['val'])}}")
print(f"测试集: {{len(splits['test'])}}")
""")