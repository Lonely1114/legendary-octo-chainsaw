# scripts

可复用的脚本。都是独立可运行的，改改参数就能用。

| 文件 | 作用 |
|---|---|
| `krea2_gen.py` | 通用出图（支持两遍法、LoRA、否定词自检） |
| `panels_template.py` | 分格规格模板（含表情库 + 镜头库） |
| `compose.py` | 排版成册（版式 + 气泡 + 禁则折行 + PDF） |
| `crop_inpaint.py` | 局部重绘（裁→放大→重画→羽化贴回） |

## 快速开始

```bash
# 1. 检查环境
python krea2_gen.py --prompt "test" --size 512x512

# 2. 单张出图（带两遍法）
python krea2_gen.py --prompt "A girl in a courtyard at dawn" --size 1024x576 --two-pass

# 3. 改 panels_template.py 写你的分格
python panels_template.py        # 检查格数/无对白比例/镜头分布

# 4. 排版
from compose import build_page, to_pdf
```

## 环境变量

```bash
COMFY_URL=http://127.0.0.1:8188    # 默认值
```

## 依赖

- Python 3.10+
- Pillow（只有 compose.py 和 crop_inpaint.py 需要）
- 无需 requests，用标准库 urllib
