# 模范图 · 后入位（参考图方案）

> ⚠️ **NSFW** — 本目录含成人内容示例，仅供技术参考。

这张是七轮实验后**第一个全项通过**的成人场景图。它同时验证了三件事：

1. **参考图锁脸**——胡桃的脸是参考图给的，不是文字描述给的
2. **后入位的几何最可靠**——侧后方视角，交合处完全可见
3. **男性全身位置写死后，性器不会跑到体外**

---

## 图

![后入位模范图](ref-doggy-reference.png)

参考图本身： [ht-char-reference.png](ht-char-reference.png)

---

## 完整参数

```yaml
# 模型
diffusion_models: lustify-v10-krea-turbo-int8_convrot.safetensors
text_encoders:    qwen3vl_4b_fp8_scaled.safetensors   # type=krea2
vae:              qwen_image_vae.safetensors
lora:             无

# 采样
steps: 8
cfg: 1.0
sampler: euler
scheduler: simple
denoise: 1.0

# 尺寸
1024 x 1024
```

---

## 节点接线

```
CLIPLoader(qwen3vl_4b_fp8_scaled, type=krea2)
  └─ TextEncodeQwenImageEditPlus(clip, prompt, image1=ht-char-reference.png, vae 留空)
       ├─ → KSampler.positive
       └─ → ConditioningZeroOut → KSampler.negative   （CFG 1.0，负分支实际不生效）

UNETLoader(lustify-v10)
  → KSampler.model
  → VAEDecode(qwen_image_vae)
  → SaveImage
```

**注意**：`TextEncodeQwenImageEditPlus` 的 `vae` 必须留空。接 vae 会走 latent 通路，
需要额外的 `krea2_style_reference` LoRA，且参考图的纹理/颗粒会污染整帧。

---

## 完整提示词

```
Keep the same Hu Tao from Picture 1: Hu Tao from Genshin Impact: a slim young woman,
very long dark brown hair with reddish tips in two low twin tails, red plum-blossom eyes
with flower-shaped pupils, a black wide-brimmed hat with a red plum blossom ornament and
a wooden talisman, a dark brown tailcoat with gold trim over a red high-collared shirt,
black shorts, white thigh-high socks with red ribbon garters, dark red boots.
CAMERA: Close shot from a low rear three-quarter angle on their hips, filling the frame.
a slender young woman with long dark brown twin tails, a black hat with red plum flowers,
full round breasts with pale pink nipples, a narrow waist, curved hips, a shaved smooth vulva.
a lean young man with short braided blonde hair, golden eyes, a flat muscular chest,
broad shoulders, narrow hips, an erect penis.
The woman is on all fours on the futon, her chest lowered to the sheets, her back arched,
her hips raised up behind her.
The man kneels upright directly behind her, both of his knees planted on the futon
between her calves, his chest leaning forward over her lower back,
his hips pressed flush against her raised ass.
His erect penis has gone inside her from behind: only the base of the shaft is visible
where their bodies meet, the rest hidden inside her, her pale ass cheeks framing him.
Her face stays exactly as in Picture 1, same eyes, same face shape, same hair.
Setting: white rumpled linen. Light: soft overcast daylight, neutral white balance,
even illumination, faint cool shadows.
Skin: pale porcelain white skin, snowy and even, cool neutral tone.
Two-dimensional anime illustration, clean cel-shaded colour, crisp contour lines, matte paper texture.
```

---

## 这张图为什么能成

### 1. 男性全身位置写死了

```
The man kneels upright directly behind her, both of his knees planted on the futon
between her calves, his chest leaning forward over her lower back,
his hips pressed flush against her raised ass.
```

| 项 | 内容 |
|---|---|
| 躯干朝向 | `kneels upright directly behind her` |
| 腿的位置 | `both of his knees planted between her calves` |
| 接触面 | `his hips pressed flush against her raised ass` |

三项写全，物理关系才成立。只写「性器进去了」会让模型把茎画在体外。

### 2. 插入用「可见部分」

```
His erect penis has gone inside her from behind: only the base of the shaft is visible
where their bodies meet, the rest hidden inside her.
```

不写 `inside`（抽象状态），写 `only the base visible` + `the rest hidden`（画面事实）。

### 3. 面部交给参考图

```
Keep the same Hu Tao from Picture 1: <完整外貌>
Her face stays exactly as in Picture 1, same eyes, same face shape, same hair.
```

文字描述长相无效，必须挂参考图。`Picture 1` 要点名，否则图被忽略。

### 4. 肤色用中性光

```yaml
light: soft overcast daylight, neutral white balance   # 不用暖灯笼光
skin:  pale porcelain white skin, cool neutral tone
```

暖光会把皮肤推红推黄；中性阴天光才是白皙肤色。

---

## 复现步骤

1. 把 `ht-char-reference.png` 放到 ComfyUI 的 `input/` 目录
2. 用上面的节点接线和提示词
3. 按参数出图

参考图要求：单姿势、正面、平光、纯背景、全身入画。参考图决定脸、比例、服装——
**先把参考图做对，再做正片**。

---

## 同批次其他可用体位

| 体位 | 状态 | 备注 |
|---|---|---|
| 后入（本图） | ✅ | 侧后方视角最稳 |
| 反骑乘 | ✅ | 背对男方，从后方看 |
| 传教士 | ✅ | 侧面视角 |
| 单人器官特写 | ✅ | 纯度优先，只描述一个性别 |
| 正面骑乘 | ❌ | 插入点被两人身体夹住，任何角度都难 |
| POV 视角 | ❌ | 会把拍摄者实体化，生成本不该有的人 |
