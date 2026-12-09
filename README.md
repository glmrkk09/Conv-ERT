<div align="center">

<img src="assets/banner.svg" alt="Conv;ERT - Edge Runtime Toolkit" width="100%">

<br>

**Free, private file, unit and code converters. Everything runs in your browser.**
No uploads. No accounts. No server. One single `index.html`.

<br>

![Single file](https://img.shields.io/badge/single%20file-index.html-ff8a3d?style=for-the-badge&logo=html5&logoColor=white)
![No server](https://img.shields.io/badge/server-none-2fb344?style=for-the-badge)
![Private](https://img.shields.io/badge/uploads-zero-0e0f11?style=for-the-badge&logo=lock&logoColor=white)
![WebGPU](https://img.shields.io/badge/WebGPU-accelerated-7c5cff?style=for-the-badge)

[**Features**](#-features) &nbsp;•&nbsp; [**AI models**](#-ai-models) &nbsp;•&nbsp; [**Usage**](#-usage) &nbsp;•&nbsp; [**Licenses**](#-licenses)

</div>

---

> [!IMPORTANT]
> **Your files never leave your device.** All conversion and all AI processing happens locally in your browser. Nothing is uploaded to any server.

> [!NOTE]
> **First use downloads things.** Some tools download a library or an AI model once (from jsDelivr, Hugging Face or GitHub). After that they work from the browser cache. Use Wi-Fi for the big models.

> [!WARNING]
> **Check licenses before commercial use.** RMBG-1.4 is **non-commercial**, Robust Video Matting is **GPL-3.0**, and lamejs is **LGPL-3.0**. See [Licenses](#-licenses).

---

## 📑 Contents

- [Features](#-features)
- [AI models](#-ai-models)
  - [Remove background](#1-remove-background-image)
  - [AI Upscale](#2-ai-upscale)
  - [Video background remove](#3-video-background-remove)
  - [Image to text (OCR)](#4-image-to-text-ocr)
- [The models folder](#-the-models-folder)
- [Usage](#-usage)
- [Browser and device notes](#-browser-and-device-notes)
- [Libraries](#-libraries)
- [Licenses](#-licenses)

---

## ✨ Features

### 🖼️ Images
- Image to Base64 and Base64 to Image
- HEIC to JPG, PNG or WebP
- Compress image (by quality or a target size in KB)
- Remove background (AI, 4 quality levels)
- Image to text (OCR, 14 languages)
- QR code generator (PNG and SVG)
- QR code reader (from a photo or your camera)
- AI Upscale (Real-ESRGAN, AnimeVideo v3, PULSE, Rybu, SPAN, Nomos, LSDIR)

### 🎬 Video and audio
- Video to MP4, WebM and GIF
- Change FPS and compress video
- Extract audio and audio converter
- Video background remove (Robust Video Matting)
- Audio spectrum visualizer
- Lyrics video maker

### 💼 Work and office
- Password generator, UUID generator
- Percentage calculator, tax / VAT / discount calculator, hourly pay calculator
- Working days calculator, time zone planner
- Regex tester, lorem ipsum generator

### 🗂️ Files and dev
- Extract ZIP and ZIP maker (big files)
- SVG to Alight Motion XML
- Currency converter

---

## 🤖 AI models

Every AI tool runs on your device with [ONNX Runtime Web](https://github.com/microsoft/onnxruntime) or [Transformers.js](https://github.com/huggingface/transformers.js). WebGPU is used when your browser has it, with an automatic fallback to CPU (WASM).

### 1. Remove background (image)

| Quality | Model | Source | Size | How it loads |
|---|---|---|---|---|
| **Low** | U²-Netp | [GitHub: xuebinqin/U-2-Net](https://github.com/xuebinqin/U-2-Net) | ~5 MB | **You provide** `models/u2netp.onnx` |
| **Medium** | RMBG-1.4 (BRIA AI) | [Hugging Face: briaai/RMBG-1.4](https://huggingface.co/briaai/RMBG-1.4) | ~44 MB | Auto download (Transformers.js) |
| **High (BiRefNet 512)** | BiRefNet Lite 512 | [Hugging Face: studioludens/birefnet-lite-512](https://huggingface.co/studioludens/birefnet-lite-512) | varies | Auto download (Transformers.js, fp16, WebGPU, WASM fallback) |
| **High (BiRefNet 2K)** | BiRefNet Lite 2K | [Hugging Face: anudit/BiRefNet_lite-2K-ONNX](https://huggingface.co/anudit/BiRefNet_lite-2K-ONNX) | ~90 MB | Auto download (`onnx/model_fp16.onnx`, onnxruntime-web) |

- BiRefNet original project: [GitHub: ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet)
- BiRefNet 2K uses a 1024×1024 input (512×512 on phones) with ImageNet normalization (mean `[0.485, 0.456, 0.406]`, std `[0.229, 0.224, 0.225]`).

> [!NOTE]
> The standard BiRefNet ONNX exports use a deformable-convolution operator that many browsers and phones (CPU/WASM) can't run. When a High model fails, Conv;ERT automatically switches to a web-ready BiRefNet Lite build ([clevr-tools/birefnet-lite-web](https://huggingface.co/clevr-tools/birefnet-lite-web), 768 px on WebGPU, 512 px on CPU and phones).

> [!NOTE]
> Both **High** models give finer edges (hair, fur, glass). **2K** is the most detailed but the heaviest.

### 2. AI Upscale

Model files are read from your `models/` folder first. Some models also have a public download fallback (see the **Fallback** column). For the others you add the file yourself.

The model picker groups models into **Anime & Art** and photo tiers (**Low**, **Medium**, **High**, **Very high**), colour-coded by speed.

#### 📷 Photo models

| Model | File in `models/` | Size | Best for | Fallback | Source |
|---|---|---|---|---|---|
| 2x NomosUni SPAN | `2xNomosUni_span_multijpg_ldl.onnx` | 1.7 MB | Native 2x, smooth photos | No | [OpenModelDB](https://openmodeldb.info/) |
| 4x NomosWebPhoto RealPLKSR | `4xNomosWebPhoto_RealPLKSR.onnx` | 28 MB | Best 4x photos, noise and JPEG | No | [OpenModelDB](https://openmodeldb.info/) |
| 4x ClearReality V1 (SPAN) | `4x-ClearRealityV1.onnx` | 1.6 MB | Smooth web photos | No | [OpenModelDB](https://openmodeldb.info/) |
| 4x LSDIR Compact C | `4xLSDIRCompactC.onnx` | 1.2 MB | Clean photos with JPEG or noise | No | [OpenModelDB](https://openmodeldb.info/) |
| Real-ESRGAN General x4v3 | `realesr-general-x4v3.onnx` | 4.6 MB | Fast all-rounder, smoothest (can look waxy) | Yes ([tinier-upscale-models](https://huggingface.co/jonathanst29/tinier-upscale-models)) | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) |
| 4x Nomos8k SPAN | `4xNomos8k_span_otf_medium_fp32_opset17.onnx` | 1.6 MB | Sharp and smooth | No | [OpenModelDB](https://openmodeldb.info/) |
| 4x LSDIR Compact | `4xLSDIRCompact.onnx` | 1.2 MB | Clean sources only | No | [OpenModelDB](https://openmodeldb.info/) |
| Real-ESRGAN x4plus (FP16) | `realesrgan_x4plus_fp16.onnx` | 33 MB | Max photo detail | No | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) |
| Real-ESRGAN x4plus (FP32) | `realesrgan_x4plus.onnx` | 67 MB | Same as FP16, GPU needed | Yes ([tinier-upscale-models](https://huggingface.co/jonathanst29/tinier-upscale-models)) | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) |

#### 🎨 Anime and art models

| Model | File in `models/` | Size | Speed | Best for | Fallback | Source |
|---|---|---|---|---|---|---|
| Real-ESRGAN x4plus Anime 6B | `RealESRGAN_x4plus_anime_6B.onnx` | 18 MB | Medium | Anime, cartoons, art | Yes ([baker76/upscale-models](https://huggingface.co/baker76/upscale-models)) | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) |
| Real-ESRGAN AnimeVideo v3 | `realesr-animevideov3-x4.onnx` | 2.4 MB | Very fast | Fast anime, clean lines | Yes ([xiaojiaenen/lingtuan-sr-models](https://huggingface.co/xiaojiaenen/lingtuan-sr-models)) | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) |
| PULSE 4x (FP16) | `4x_pulse_fp16.onnx` | 0.7 MB | Very fast | Tiny, sharp anime and art | Yes ([inYourOwnBrowser/PULSE](https://huggingface.co/inYourOwnBrowser/PULSE)) | [Hugging Face: PULSE](https://huggingface.co/inYourOwnBrowser/PULSE) |
| 4x Rybu | `4x_rybu.onnx` | 5 MB | Fast | Community anime model | No | [OpenModelDB](https://openmodeldb.info/) |

Related projects: [SPAN architecture](https://github.com/hongyuanyu/SPAN), [LSDIR dataset](https://github.com/ofsoundof/LSDIR), [Phhofm models](https://github.com/Phhofm/models) (Nomos, ClearReality and more).

> [!NOTE]
> **OpenModelDB models** are usually published as `.pth` files only. Convert them to ONNX (opset 17, for example with chaiNNer or spandrel) and put the result in `models/`.

> [!TIP]
> **FP16 twins.** These models have an optional `<file>_fp16.onnx` version (half the size, often faster): 2x NomosUni, NomosWebPhoto, ClearReality, LSDIR Compact C, Nomos8k, LSDIR Compact, General x4v3 and Anime 6B. If your GPU supports it the app picks it automatically, otherwise it uses the normal file. x4plus, AnimeVideo v3, PULSE and Rybu have no twin.

> [!TIP]
> **Native 2x.** When you ask for 2x output, the 4x SPAN models (ClearReality, Nomos8k) switch to the native 2x NomosUni model, so no 4x work is computed and thrown away.

> [!WARNING]
> **Heavy models on phones.** `x4plus` can make a phone GPU hot and laggy. Try the SPAN models, General x4v3, AnimeVideo v3, PULSE or an FP16 build first.

### 3. Video background remove

Uses [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting), a model built for video with temporal memory, so the cutout doesn't flicker frame to frame.

| Quality | Model | File | Size | Download fallback |
|---|---|---|---|---|
| **Low** | RVM MobileNetV3 | `rvm_mobilenetv3_fp32.onnx` | ~15 MB | [GitHub releases v1.0.0](https://github.com/PeterL1n/RobustVideoMatting/releases/tag/v1.0.0) |
| **Medium** | RVM ResNet50 (FP16) | `rvm_resnet50_fp16.onnx` | ~51 MB | [GitHub releases v1.0.0](https://github.com/PeterL1n/RobustVideoMatting/releases/tag/v1.0.0) |
| **High** | RVM ResNet50 (FP16), high detail | `rvm_resnet50_fp16.onnx` (same file) | ~51 MB | [GitHub releases v1.0.0](https://github.com/PeterL1n/RobustVideoMatting/releases/tag/v1.0.0) |

> [!NOTE]
> Transparent export is **WebM with alpha**. Many phone galleries and plain MP4 players show it as black. Open it in an editor or player that supports alpha.

### 4. Image to text (OCR)

Uses [Tesseract.js](https://github.com/naptha/tesseract.js). The language data downloads on first use, so no file is needed in `models/`.

---

## 📁 The models folder

Put model files in a `models/` folder **next to `index.html`**:

```text
index.html
models/
├── u2netp.onnx                          # Remove background: Low (required for Low)
├── realesrgan_x4plus_fp16.onnx          # AI Upscale (optional)
├── RealESRGAN_x4plus_anime_6B.onnx
├── realesr-animevideov3-x4.onnx
├── 4x_pulse_fp16.onnx
├── 4x_rybu.onnx
├── 4xNomosWebPhoto_RealPLKSR.onnx
├── 2xNomosUni_span_multijpg_ldl.onnx
└── ...                                  # any other models you want
```

- Models with a download fallback work without the folder.
- Use the **AI models on this device** panel to see what is downloaded, download all, or delete.
- GitHub's web upload stops at **25 MB per file**. Use `git push` for bigger models.

Browser cache names used: `cvert-bg-v1` (background), `cvert-esrgan-v1` (upscale), `cvert-vbg-v1` (video).

---

## 🚀 Usage

No build step.

1. Download `index.html` (and your `models/` folder if you use local models).
2. Open it in a modern browser, **or** host it on any static host (GitHub Pages, Netlify, x10hosting).

---

## 🌐 Browser and device notes

- **Best:** current Chrome or Edge, because WebGPU gives the biggest speedup.
- **Firefox and Safari:** work, but AI tools may fall back to CPU and run slower.
- **Phones:** large photos can take a minute, and heavy models can run hot. Pick lighter models.

---

## 📚 Libraries

| Library | Used for |
|---|---|
| [ONNX Runtime Web](https://github.com/microsoft/onnxruntime) | Runs the AI models |
| [Transformers.js](https://github.com/huggingface/transformers.js) | AI engine |
| [Tesseract.js](https://github.com/naptha/tesseract.js) | OCR |
| [PDF.js](https://github.com/mozilla/pdf.js) | Reads PDF files |
| [pdf-lib](https://github.com/Hopding/pdf-lib) | Edits PDF files |
| [docx](https://github.com/dolanmiu/docx) | Makes Word files |
| [mammoth](https://github.com/mwilliamson/mammoth.js) | Word to HTML and text |
| [SheetJS](https://github.com/SheetJS/sheetjs) | Excel files |
| [js-yaml](https://github.com/nodeca/js-yaml), [marked](https://github.com/markedjs/marked) | YAML and Markdown |
| [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) | QR codes |
| [mp4-muxer](https://github.com/Vanilagy/mp4-muxer), [fflate](https://github.com/101arrowz/fflate) | MP4 video and ZIP |
| [heic2any](https://github.com/alexcorvi/heic2any) | HEIC photos |
| [jSquash](https://github.com/jamsinclair/jSquash) | AVIF images |
| [lamejs](https://github.com/zhuker/lamejs) | MP3 encoding |

---

## ⚖️ Licenses

| Item | License |
|---|---|
| U²-Netp | Apache-2.0 |
| RMBG-1.4 (BRIA AI) | **Non-commercial** |
| BiRefNet Lite 512 / 2K | Check each model page |
| Real-ESRGAN models (x4plus, Anime 6B, General x4v3, AnimeVideo v3) | BSD-3-Clause |
| PULSE | MIT |
| SPAN, Nomos, ClearReality, LSDIR, Rybu models | Varies, check each model page |
| Robust Video Matting | **GPL-3.0** |
| lamejs | **LGPL-3.0** |
| Most other libraries | MIT or Apache-2.0 |

> [!CAUTION]
> Licenses are listed to the best of our knowledge. Always check each project's page for exact terms, especially before commercial use.

Conv;ERT is provided "as is", without warranty of any kind. Third-party libraries and AI models belong to their authors and keep their own licenses. Product and project names are trademarks of their owners.

---

<div align="center">

<img src="assets/logo.svg" alt="Conv;ERT" width="56">

**Conv;ERT** · Edge Runtime Toolkit

&copy; 2026 mrk

</div>
