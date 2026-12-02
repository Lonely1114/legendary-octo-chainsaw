# -*- coding: utf-8 -*-
"""《雨夜的客人》v4 —— 官方 Route A + 完整镜头语言（spec3）"""
import argparse, json, os, sys, time, urllib.request, urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec3 import PANELS, build_prompt

API = "http://127.0.0.1:8188"
WORK = os.path.dirname(os.path.abspath(__file__))

UNET = "lustify-v10-krea-turbo-int8_convrot.safetensors"
CLIP = "qwen3vl_4b_fp8_scaled.safetensors"
VAE = "qwen_image_vae.safetensors"
SPLIT = 0.25


def post(path, payload, timeout=120):
    r = urllib.request.Request(API + path, data=json.dumps(payload).encode(),
                               headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=timeout) as x:
        return json.loads(x.read().decode())


def get(path, timeout=30):
    with urllib.request.urlopen(API + path, timeout=timeout) as x:
        return json.loads(x.read().decode())


def make_wf(p, seed, tag):
    w, h = p["size"]
    prompt = build_prompt_for(p)
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": CLIP, "type": "krea2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "4": {"class_type": "ModelSamplingAuraFlow", "inputs": {"shift": 4.0, "model": ["1", 0]}},
        "30": {"class_type": "LoadImage", "inputs": {"image": p["ref"]}},
        "5": {"class_type": "TextEncodeQwenImageEditPlus",
              "inputs": {"clip": ["2", 0], "prompt": prompt, "image1": ["30", 0]}},
        "40": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "41": {"class_type": "PrimitiveFloat", "inputs": {"value": SPLIT}},
        "42": {"class_type": "ConditioningSetTimestepRange",
               "inputs": {"conditioning": ["40", 0], "start": 0.0, "end": ["41", 0]}},
        "43": {"class_type": "ConditioningSetTimestepRange",
               "inputs": {"conditioning": ["5", 0], "start": ["41", 0], "end": 1.0}},
        "44": {"class_type": "ConditioningCombine",
               "inputs": {"conditioning_1": ["42", 0], "conditioning_2": ["43", 0]}},
        "6": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["44", 0]}},
        "7": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "8": {"class_type": "KSampler", "inputs": {
            "seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": "euler", "scheduler": "beta",
            "denoise": 1.0, "model": ["4", 0], "positive": ["44", 0], "negative": ["6", 0],
            "latent_image": ["7", 0]}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"filename_prefix": tag, "images": ["9", 0]}},
    }


from prompt_spec import explicit, solo, scene


def build_prompt_for(p):
    if not p["body_f"] and not p["body_m"]:
        return scene(p["act"], p["cam"], p["env"], p["mood"], p["light"])
    if p["body_f"] and not p["body_m"]:
        return solo(p["body_f"], p["act"], p["cam"], p["env"], p["mood"], p["arousal"], p["light"])
    return explicit(p["act"], p["cam"], p["env"], p["mood"], p["body_f"], p["body_m"],
                    p["arousal"], p["light"])


def run_panel(key, seed, suffix=""):
    p = PANELS[key]
    os.makedirs(os.path.join(WORK, "prompts4"), exist_ok=True)
    with open(os.path.join(WORK, "prompts4", f"{key}{suffix}.txt"), "w", encoding="utf-8") as f:
        f.write(build_prompt_for(p))
    t0 = time.time()
    try:
        pid = post("/prompt", {"prompt": make_wf(p, seed, f"V5_{key.replace('-', '_')}{suffix}")})["prompt_id"]
    except urllib.error.HTTPError as e:
        return False, e.read().decode(errors="replace")[:200]
    while time.time() - t0 < 900:
        h = get("/history/" + pid)
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("completed"):
                return True, round(time.time() - t0)
            if st.get("status_str") == "error":
                return False, st["messages"][-1][1].get("exception_message", "")[:200]
        time.sleep(2)
    return False, "timeout"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--page", default="")
    ap.add_argument("--seed", type=int, default=202612400)
    a = ap.parse_args()
    keys = [a.only] if a.only else [k for k in PANELS if (not a.page or PANELS[k]["page"] == a.page)]
    print(f"待生成 {len(keys)} 格（官方RouteA + 镜头语言）", flush=True)
    for i, k in enumerate(keys):
        ok, info = run_panel(k, a.seed + i * 41)
        print(f"[{'OK' if ok else 'ERR'}] {k}  {info}{'s' if ok else ''}", flush=True)
