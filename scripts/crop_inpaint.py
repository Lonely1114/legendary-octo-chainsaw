# -*- coding: utf-8 -*-
"""
crop 局部重绘：裁出区域 → 放大 3 倍 → 重画 → 羽化贴回

适用：全身图里某个局部像素太少，结构出不来。

关键参数（实测）：
    denoise  0.42~0.45   (>0.55 会重画周围；<0.35 出不来结构)
    feather  44 px       (24 太硬有缝)
    scale    3.0         (2 倍不够；4 倍在 8G 上易崩)

★ 坑：局部 prompt 不能带完整 identity（否则会画成小头像），
      要写独立描述，只讲该区域里看得见的东西。
"""
import json, os, time, urllib.request

API = os.environ.get("COMFY_URL", "http://127.0.0.1:8188")

UNET = "krea2_turbo_int8_convrot.safetensors"
CLIP = "qwen3vl_4b_fp8_scaled.safetensors"
VAE = "qwen_image_vae.safetensors"

# 局部重绘 prompt 示例：只描述该区域
PROMPT_LOCAL = (
    "Extreme close-up of smooth skin and soft fabric filling the frame, "
    "warm lamplight across the surface, clean even tone throughout, "
    "a soft highlight along the curve, matte paper texture"
)


def post(path, payload, timeout=120):
    req = urllib.request.Request(
        API + path, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def build(image_name, region, prompt, seed,
          denoise=0.44, scale=3.0, feather=44,
          page_w=928, page_h=1152, prefix="CROPFIX"):
    """
    image_name: 已放在 ComfyUI input/ 目录的文件名
    region: (x1, y1, x2, y2) 归一化 0~1
    """
    x1, y1, x2, y2 = [int(round(v * d)) for v, d in zip(region, (page_w, page_h, page_w, page_h))]
    cw, ch = x2 - x1, y2 - y1
    sw, sh = (int(cw * scale) // 16) * 16, (int(ch * scale) // 16) * 16

    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": CLIP, "type": "krea2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "5": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["4", 0]}},
        "6": {"class_type": "LoadImage", "inputs": {"image": image_name}},
        "7": {"class_type": "ImageCrop", "inputs": {"image": ["6", 0],
                                                    "width": cw, "height": ch, "x": x1, "y": y1}},
        "8": {"class_type": "ImageScale", "inputs": {"image": ["7", 0], "upscale_method": "lanczos",
                                                     "width": sw, "height": sh, "crop": "disabled"}},
        "9": {"class_type": "VAEEncode", "inputs": {"pixels": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "KSampler", "inputs": {
            "model": ["1", 0], "positive": ["4", 0], "negative": ["5", 0],
            "latent_image": ["9", 0], "seed": seed, "steps": 10, "cfg": 1.0,
            "sampler_name": "er_sde", "scheduler": "beta", "denoise": denoise}},
        "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["3", 0]}},
        "12": {"class_type": "ImageScale", "inputs": {"image": ["11", 0], "upscale_method": "lanczos",
                                                      "width": cw, "height": ch, "crop": "disabled"}},
        "13": {"class_type": "SolidMask", "inputs": {"value": 1.0, "width": cw, "height": ch}},
        "14": {"class_type": "FeatherMask", "inputs": {"mask": ["13", 0],
                                                       "left": feather, "top": feather,
                                                       "right": feather, "bottom": feather}},
        "15": {"class_type": "ImageCompositeMasked", "inputs": {
            "destination": ["6", 0], "source": ["12", 0],
            "x": x1, "y": y1, "resize_source": False, "mask": ["14", 0]}},
        "16": {"class_type": "SaveImage", "inputs": {"images": ["15", 0], "filename_prefix": prefix}},
    }


def run(workflow, timeout=900):
    pid = post("/prompt", {"prompt": workflow})["prompt_id"]
    t0 = time.time()
    while time.time() - t0 < timeout:
        with urllib.request.urlopen(f"{API}/history/{pid}", timeout=30) as r:
            h = json.loads(r.read().decode())
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("completed"):
                return True, [i["filename"] for o in h[pid].get("outputs", {}).values()
                              for i in o.get("images", [])]
            if st.get("status_str") == "error":
                return False, st["messages"][-1][1].get("exception_message", "")[:300]
        time.sleep(2)
    return False, "timeout"


if __name__ == "__main__":
    print(__doc__)
    print("\n用法：")
    print("  1. 把图拷到 ComfyUI/input/ 目录（LoadImage 只能读 input）")
    print("  2. wf = build('my.png', (0.31, 0.68, 0.69, 0.85), PROMPT_LOCAL, 1234)")
    print("  3. ok, files = run(wf)")
