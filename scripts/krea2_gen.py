# -*- coding: utf-8 -*-
"""
Krea 2 通用出图工具
只依赖标准库 + requests 风格的 urllib，直接调 ComfyUI API。

用法：
    python krea2_gen.py --prompt "..." --size 1024x1024 --seed 1
"""
import argparse, json, os, sys, time, urllib.request, urllib.error

API = os.environ.get("COMFY_URL", "http://127.0.0.1:8188")

UNET = "krea2_turbo_int8_convrot.safetensors"
CLIP = "qwen3vl_4b_fp8_scaled.safetensors"
VAE = "qwen_image_vae.safetensors"


def post(path, payload, timeout=120):
    req = urllib.request.Request(
        API + path, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def get(path, timeout=30):
    with urllib.request.urlopen(API + path, timeout=timeout) as r:
        return json.loads(r.read().decode())


def health():
    try:
        v = get("/system_stats")["system"]["comfyui_version"]
        print(f"ComfyUI {v} OK")
        return True
    except Exception as e:
        print(f"ComfyUI 不可达: {e}")
        return False


def free_vram():
    try:
        post("/free", {"unload_models": True, "free_memory": True}, timeout=30)
        print("显存已释放")
    except Exception as e:
        print(f"释放失败: {e}")


def build_workflow(prompt, seed, w, h, lora=None, lora_strength=0.8,
                   steps=8, cfg=1.0, sampler="euler", scheduler="simple",
                   two_pass=False):
    """两遍法：pass1 出图 → DeGrid → 锐化 → pass2 低 denoise 重采。"""
    wf = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": CLIP, "type": "krea2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "5": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["4", 0]}},
        "6": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
    }
    model_src = ["1", 0]
    if lora:
        wf["20"] = {"class_type": "LoraLoaderModelOnly",
                    "inputs": {"model": ["1", 0], "lora_name": lora,
                               "strength_model": lora_strength}}
        model_src = ["20", 0]

    wf["7"] = {"class_type": "KSampler", "inputs": {
        "model": model_src, "positive": ["4", 0], "negative": ["5", 0],
        "latent_image": ["6", 0], "seed": seed, "steps": steps, "cfg": cfg,
        "sampler_name": sampler, "scheduler": scheduler, "denoise": 1.0}}
    wf["8"] = {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["3", 0]}}

    if not two_pass:
        wf["9"] = {"class_type": "SaveImage",
                   "inputs": {"images": ["8", 0], "filename_prefix": "K2"}}
        return wf

    wf["10"] = {"class_type": "VAEDeGrid", "inputs": {
        "image": ["8", 0], "enabled": True, "mode": "auto", "limit": 0.02,
        "skip_when_clean": True, "grid_gain": 10.0, "grid_view": "4x zoom"}}
    wf["11"] = {"class_type": "ImageSharpen", "inputs": {
        "image": ["10", 0], "sharpen_radius": 1, "sigma": 0.5, "alpha": 0.8}}
    wf["12"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["11", 0], "vae": ["3", 0]}}
    wf["13"] = {"class_type": "KSampler", "inputs": {
        "model": model_src, "positive": ["4", 0], "negative": ["5", 0],
        "latent_image": ["12", 0], "seed": seed, "steps": 4, "cfg": cfg,
        "sampler_name": "euler", "scheduler": scheduler, "denoise": 0.25}}
    wf["14"] = {"class_type": "VAEDecode", "inputs": {"samples": ["13", 0], "vae": ["3", 0]}}
    wf["15"] = {"class_type": "SaveImage",
                "inputs": {"images": ["14", 0], "filename_prefix": "K2_2P"}}
    return wf


def generate(prompt, seed=1, size=(1024, 1024), prefix="K2", wait=True, **kw):
    w, h = size
    wf = build_workflow(prompt, seed, w, h, **kw)
    wf["9" if not kw.get("two_pass") else "15"]["inputs"]["filename_prefix"] = prefix
    pid = post("/prompt", {"prompt": wf, "client_id": "krea2"})["prompt_id"]
    if not wait:
        return pid
    t0 = time.time()
    while time.time() - t0 < 900:
        hh = get(f"/history/{pid}")
        if pid in hh:
            st = hh[pid].get("status", {})
            if st.get("completed"):
                files = [i["filename"] for o in hh[pid].get("outputs", {}).values()
                         for i in o.get("images", [])]
                return True, files, round(time.time() - t0)
            if st.get("status_str") == "error":
                return False, st["messages"][-1][1].get("exception_message", "")[:300], 0
        time.sleep(2)
    return False, "timeout", 0


NEG_CHECK = r"\b(no|not|without|none|never|nothing|nobody|avoid|absence)\b"


def audit_negatives(prompt):
    """出图前自检：否定词会反向强化，应为 0。"""
    import re
    hits = re.findall(NEG_CHECK, prompt, re.I)
    if hits:
        print(f"[警告] 含否定词 {hits}，建议改正面描述")
    return hits


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--size", default="1024x1024")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--lora", default=None)
    ap.add_argument("--lora-strength", type=float, default=0.8)
    ap.add_argument("--two-pass", action="store_true")
    ap.add_argument("--prefix", default="K2")
    a = ap.parse_args()

    if not health():
        sys.exit(1)
    audit_negatives(a.prompt)
    w, h = [int(x) for x in a.size.lower().split("x")]
    ok, res, dt = generate(a.prompt, a.seed, (w, h), a.prefix,
                           lora=a.lora, lora_strength=a.lora_strength,
                           two_pass=a.two_pass)
    print("OK" if ok else "ERR", res, f"{dt}s")
