# Conv;ERT

**Edge Runtime Toolkit** — free, private file, unit and code converters that run entirely in your browser. No uploads, no accounts, no server. Everything is a single `index.html`.

## Features

**Images**
- Image to Base64 / Base64 to Image
- HEIC to JPG, PNG or WebP
- Compress image (quality or target size in KB)
- Remove background (AI, 4 quality levels, see below)
- Image to text (OCR, 14 languages)
- QR code generator (PNG and SVG)
- AI upscale (Real-ESRGAN, SPAN, Nomos and more)

**Video and audio**
- Video to MP4 / WebM / GIF
- Change FPS, compress video
- Extract audio, audio converter
- Video background remove (Robust Video Matting)
- Audio spectrum visualizer
- Lyrics video maker

**Files and dev**
- Extract ZIP, ZIP maker
- SVG to Alight Motion XML
- Currency converter

## Remove background models

| Quality | Model | Runtime | Notes |
|---|---|---|---|
| Low | U²-Netp | onnxruntime-web (WASM) | ~5 MB, needs `models/u2netp.onnx` |
| Medium | RMBG-1.4 (BRIA AI) | Transformers.js | ~44 MB, downloads once. Non-commercial license |
| High (BiRefNet 512) | `studioludens/birefnet-lite-512` | Transformers.js, fp16 on WebGPU, WASM fallback | Downloads once |
| High (BiRefNet 2K) | `anudit/BiRefNet_lite-2K-ONNX` (`onnx/model_fp16.onnx`) | onnxruntime-web, WebGPU with WASM fallback | 1024×1024 input (512×512 on mobile), ImageNet normalization. Downloads once |

Downloaded models are cached in the browser, so they only download the first time.

## Usage

No build step.

1. Download `index.html`.
2. Open it in a modern browser, or host it on any static host (GitHub Pages, x10hosting, Netlify, etc.).

Some tools load a library or AI model on first use (from jsDelivr, Hugging Face or GitHub), then work from cache.

### Optional: self-hosted models

Some models are read from a `models/` folder next to `index.html`:

```
index.html
models/
  u2netp.onnx          # Remove background: Low
  ...                  # AI upscale / video matting models (optional)
```

Several upscale and video matting models also have a public fallback download, so the folder is optional for those. Note that GitHub's web upload stops at 25 MB per file; use `git push` for larger models.

## Browser support

- Best on current Chrome or Edge (WebGPU gives the biggest speedup for the AI tools).
- Firefox and Safari work, but AI tools may fall back to CPU (WASM) and run slower.
- On phones, large images and heavy models can be slow or run hot. Pick lighter models there.

## Built with

ONNX Runtime Web, Transformers.js, Tesseract.js, PDF.js, pdf-lib, docx, mammoth, SheetJS, js-yaml, marked, qrcode-generator, mp4-muxer, fflate, heic2any, jSquash AVIF, lamejs.

## Licenses

Conv;ERT is provided "as is", without warranty of any kind. Third-party libraries and AI models belong to their authors and keep their own licenses. Check each model's license before commercial use, especially RMBG-1.4 (non-commercial) and Robust Video Matting (GPL-3.0).

&copy; 2026 mrk
