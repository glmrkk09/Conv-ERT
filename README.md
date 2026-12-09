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

[**Features**](#-features) &nbsp;•&nbsp; [**AI models**](#-ai-models) &nbsp;•&nbsp; [**Usage**](#-usage) &nbsp;•&nbsp; [**Licenses**](#licenses)

</div>

---

> [!IMPORTANT]
> **Your files never leave your device.** All conversion and all AI processing happens locally in your browser. Nothing is uploaded to any server.

> [!NOTE]
> **First use downloads things.** Some tools download a library or an AI model once (from jsDelivr, Hugging Face or GitHub). After that they work from the browser cache. Use Wi-Fi for the big models.

> [!WARNING]
> **Check licenses before commercial use.** RMBG-1.4 is **non-commercial**, Robust Video Matting is **GPL-3.0**, and lamejs is **LGPL-3.0**. See [Licenses](#licenses).

---

## 👋 How to use it

Open the website and pick a tool. **You don't install anything and you don't need any files.**

- Most tools work right away.
- Some tools download a library or an AI model the first time you use them. Use Wi-Fi for the big ones. After that they work from your browser's storage, even offline.
- To see what is stored on your device, or to delete it, open **Activity → AI models on this device**.

---

## 📑 Contents

- [Features](#-features)
- [AI models](#-ai-models)
  - [Remove background](#1-remove-background-image)
  - [AI Upscale](#2-ai-upscale)
    - [Examples](#examples)
  - [Video background remove](#3-video-background-remove)
  - [Image to text (OCR)](#4-image-to-text-ocr)
- [Usage](#-usage)
- [Browser and device notes](#-browser-and-device-notes)
- [Libraries](#-libraries)
- [Licenses](#licenses)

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

| Quality | Model | Source | Size |
|---|---|---|---|
| **Low** | U²-Netp | [GitHub: xuebinqin/U-2-Net](https://github.com/xuebinqin/U-2-Net) | ~5 MB |
| **Medium** | RMBG-1.4 (BRIA AI) | [Hugging Face: briaai/RMBG-1.4](https://huggingface.co/briaai/RMBG-1.4) | ~44 MB |
| **High (BiRefNet 512)** | BiRefNet Lite 512 | [Hugging Face: studioludens/birefnet-lite-512](https://huggingface.co/studioludens/birefnet-lite-512) | varies |
| **High (BiRefNet 2K)** | BiRefNet Lite 2K | [Hugging Face: anudit/BiRefNet_lite-2K-ONNX](https://huggingface.co/anudit/BiRefNet_lite-2K-ONNX) | ~90 MB |

- BiRefNet original project: [GitHub: ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet)
- BiRefNet 2K uses a 1024×1024 input (512×512 on phones) with ImageNet normalization (mean `[0.485, 0.456, 0.406]`, std `[0.229, 0.224, 0.225]`).

> [!NOTE]
> The standard BiRefNet ONNX exports use a deformable-convolution operator that many browsers and phones (CPU/WASM) can't run. When a High model fails, Conv;ERT automatically switches to a web-ready BiRefNet Lite build ([clevr-tools/birefnet-lite-web](https://huggingface.co/clevr-tools/birefnet-lite-web), 768 px on WebGPU, 512 px on CPU and phones).

> [!NOTE]
> Both **High** models give finer edges (hair, fur, glass). **2K** is the most detailed but the heaviest.

### 2. AI Upscale

Models are downloaded once to your device (or are already included with the app) and then work offline.

The model picker groups models into **Anime & Art** and photo tiers (**Low**, **Medium**, **High**, **Very high**), colour-coded by speed. Results open in a before/after viewer with a draggable slider, pinch / double-tap zoom, and PNG or WebP export.

#### 📷 Photo models

| Model | Best for | Size |
|---|---|---|
| Real-ESRGAN General x4v3 | Fast all-rounder, smoothest (can look waxy) | 4.6 MB |
| Real-ESRGAN x4plus (FP32) | Same as FP16, GPU needed | 67 MB |
| 2x NomosUni SPAN | Native 2x, smooth photos | 1.7 MB |
| 4x NomosWebPhoto RealPLKSR | Best 4x photos, noise and JPEG | 28 MB |
| 4x ClearReality V1 (SPAN) | Smooth web photos | 1.6 MB |
| 4x LSDIR Compact C | Clean photos with JPEG or noise | 1.2 MB |
| 4x Nomos8k SPAN | Sharp and smooth | 1.6 MB |
| 4x LSDIR Compact | Clean sources only | 1.2 MB |
| Real-ESRGAN x4plus (FP16) | Max photo detail | 33 MB |

#### 🎨 Anime and art models

| Model | Speed | Best for | Size |
|---|---|---|---|
| Real-ESRGAN AnimeVideo v3 | Very fast | Fast anime, clean lines | 2.4 MB |
| PULSE 4x (FP16) | Very fast | Tiny, sharp anime and art | 0.7 MB |
| Real-ESRGAN x4plus Anime 6B | Medium | Anime, cartoons, art | 18 MB |
| 4x Rybu | Fast | Community anime model | 5 MB |

Related projects: [SPAN architecture](https://github.com/hongyuanyu/SPAN), [LSDIR dataset](https://github.com/ofsoundof/LSDIR), [Phhofm models](https://github.com/Phhofm/models) (Nomos, ClearReality and more), [OpenModelDB](https://openmodeldb.info/).

> [!TIP]
> **Native 2x.** When you ask for 2x output, the 4x SPAN models (ClearReality, Nomos8k) switch to the native 2x NomosUni model, so no 4x work is computed and thrown away.

> [!WARNING]
> **Heavy models on phones.** `x4plus` can make a phone GPU hot and laggy. Try the SPAN models, General x4v3, AnimeVideo v3, PULSE or an FP16 build first.

<a id="examples"></a>

#### 🖼️ Examples

Before and after results from AI Upscale. Tap an image to open it full size.

**Real-ESRGAN General x4v3 · anime art**

Before

<a href="examples/before-Real-ESRGAN_General_x4v3.png"><img src="examples/before-Real-ESRGAN_General_x4v3.png" width="640" alt="Before: Real-ESRGAN General x4v3 · anime art"></a>

After

<a href="examples/1after-Real-ESRGAN_General_x4v3.png"><img src="examples/1after-Real-ESRGAN_General_x4v3.png" width="640" alt="After: Real-ESRGAN General x4v3 · anime art"></a>

**Real-ESRGAN General x4v3 · photo**

Before

<a href="examples/1before-Real-ESRGAN_General_x4v3.jpg"><img src="examples/1before-Real-ESRGAN_General_x4v3.jpg" width="640" alt="Before: Real-ESRGAN General x4v3 · photo"></a>

After

<a href="examples/after-Real-ESRGAN_General_x4v3.png"><img src="examples/after-Real-ESRGAN_General_x4v3.png" width="640" alt="After: Real-ESRGAN General x4v3 · photo"></a>

**4x Rybu · anime art**

Before

<a href="examples/before-4k_rybu.jpg"><img src="examples/before-4k_rybu.jpg" width="640" alt="Before: 4x Rybu · anime art"></a>

After

<a href="examples/after-4x_Rybu.png"><img src="examples/after-4x_Rybu.png" width="640" alt="After: 4x Rybu · anime art"></a>

> [!NOTE]
> **Copyright of the example images.** The example pictures are shown only to demonstrate what the upscaler does. The original artwork and photos, and the upscaled versions made from them, belong to their respective artists, photographers and copyright holders. Conv;ERT does not claim any rights to them. They are not covered by this project's MIT license. If you are the owner of an image and want it credited or removed, please open an issue and it will be taken down.

### 3. Video background remove

Uses [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting), a model built for video with temporal memory, so the cutout doesn't flicker frame to frame.

| Quality | Model | Size |
|---|---|---|
| **Low** | RVM MobileNetV3 | ~15 MB |
| **Medium** | RVM ResNet50 (FP16) | ~51 MB |
| **High** | RVM ResNet50 (FP16), high detail | ~51 MB |

> [!NOTE]
> Transparent export is **WebM with alpha**. Many phone galleries and plain MP4 players show it as black. Open it in an editor or player that supports alpha.

### 4. Image to text (OCR)

Uses [Tesseract.js](https://github.com/naptha/tesseract.js). The language data downloads on first use.

---

## 🚀 Usage

1. Open the website in a modern browser.
2. Pick a tool, add your file and convert.
3. Save the result. Your files stay on your device.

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

<a id="licenses"></a>

## ⚖️ Licenses

| Item | License |
|---|---|
| Conv;ERT itself (`index.html`, `sw.js`) | MIT, see [LICENSE](LICENSE) |
| Example images in `examples/` | Not covered by MIT. Rights belong to the original artists and photographers |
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
