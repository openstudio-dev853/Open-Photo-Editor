# Open Photo Editor

## 📖 Overview

**Open Photo Editor** (`v1.0.0 "Areo"`) is a zero-bloat, native desktop image editing application engineered with **Python**, **Tkinter**, and **Pillow**. Unlike modern resource-heavy editors built on embedded web browsers, Open Photo Editor delivers instant startup times and minimal memory footprint—running effortlessly on both modern workstations and legacy 32-bit Windows 7 systems.

---

## 🖥️ Interface Preview

<p align="center">
  <img src="screenshot.png" alt="Open Photo Editor Interface" width="85%">
</p>

---

## ✨ Features

* **⚡ Ultra-Lightweight Native UI:** Distraction-free interface powered by `ttk` with built-in **Dark** and **Light** modes, plus external JSON theme customization.
* **🎨 Real-Time Image Adjustments:** Precision sliders for Brightness, Contrast, Saturation, Sharpness, and RGB Color Balance.
* **🖨️ Studio & Print Production Tools:**
  * **8x Passport Photo Sheet (`4x6 inch`):** Automated print-ready passport layout generator for photo studios.
  * **Social & Media Presets:** Instant canvas presets for YouTube Thumbnails (`1280x720`) and standard print ratios.
  * **Smart Collage Maker:** Automated `2x2` and `3x3` grid collage builder.
* **🪄 Filters & Geometric Transforms:** Grayscale, Sepia, Color Invert, Gaussian Blur, Contour, Crop, Rotate, and Mirror Flip.
* **✍️ Typography & Watermarking:** Customizable text overlay engine with font, size, and color controls.

---

## 💻 System Requirements

| Component | Minimum Requirement | Recommended |
| :--- | :--- | :--- |
| **Operating System** | Windows 7 SP1 (32-bit or 64-bit) | Windows 10 / 11 (64-bit) |
| **Processor** | 1.0 GHz x86 / x64 Processor | Dual-Core 2.0 GHz or faster |
| **Memory (RAM)** | 512 MB | 2 GB or higher |
| **Storage** | 50 MB free disk space | 100 MB free disk space |

---

## 📥 Installation

### Option 1: Official Windows Installer (Recommended)
1. Navigate to the [**Releases**](https://github.com/openstudio-dev853/Open-Photo-Editor/releases/tag/v1.0.0) section of this repository.
2. Download the latest **`OpenPhotoEditor_Setup_v1.0.0.exe`** (or `Setup.exe`) installer.
3. Run the setup wizard (packaged with **NSIS**) and follow the on-screen instructions.

### Option 2: Running from Source
To run the application directly from source or contribute to development:

```bash
# 1. Clone the repository
git clone https://github.com/openstudio-dev853/Open-Photo-Editor.git
cd Open-Photo-Editor

# 2. Install required dependencies
pip install pillow requests

# 3. Launch Open Photo Editor
python main.py
```

---

## 🏗️ Packaging & Installer Build

Open Photo Editor uses **PyInstaller** for standalone binary generation and **NSIS (Nullsoft Scriptable Install System)** for Windows deployment:

1. **Freeze Python Application:**
```bash
pyinstaller --noconsole --onefile --icon=logo.ico --name=OpenPhotoEditor main.py
```

2. **Compile NSIS Installer:**
Open `install.nsi` in **HM NIS Edit** or **MakeNSISW**, verify `SOURCE_DIR`, and compile to generate the Windows setup executable.

---

## 🌐 Open Studio Ecosystem

Open Photo Editor is the flagship graphics application of **Open Studio**, which is organized into two specialized divisions:

* **🎨 Creative Studio:**
  * **Open Photo Editor** — Lightweight desktop photo editor *(BSD 3-Clause)*
  * **PEL (Photo Editing Library)** — High-performance image processing engine *(BSD 2-Clause)*
  * **Open Video Editor & VEL** — FFmpeg & C++ powered video editing suite *(BSD 3-Clause / 2-Clause)*
* **📝 Documentary Studio:**
  * **Pino Editor** — Native Scintilla & Qt code editor with **Pino Plugin System** and **PinoIconPack** *(BSD 3-Clause / 2-Clause / 0BSD)*

---

## 📜 License & Attributions

* **Copyright © 2026-2027 Open Studio.** All rights reserved.
* Distributed under the **BSD 3-Clause License**. See [`LICENSE`](LICENSE) for complete terms.
* Third-party libraries (**Python**, **Pillow**, **Requests**) and icon attributions are detailed in [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt).
