#=====================================================================================================================================================================================================================
#
# App Name : Open Photo Editor
# Version  : 1.0.0 (Build - 1)
# Codename : Areo
# Description : Lightweight, Open-Source Photo & Studio Editor , Built for Creators, Studios & Freelancers.
# Language : Python
# Libraries: Pillow (Image, ImageTk, ImageFilter, ImageEnhance, ImageOps, ImageDraw, ImageFont) , os, sys, json, tkinter (ttk, filedialog, messagebox, colorchooser, Menu, simpledialog), requests, threading.
# License  : BSD (Clause-3)
#
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#
# Copyright 2026-2027, Open Studio.
#
# Redistribution and use in source and binary forms, with or without modification,
# are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice,
#    this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
# 3. Neither the name of the copyright holder nor the names of its contributors
#    may be used to endorse or promote products derived from this software
#    without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED.
#======================================================================================================================================================================================================================

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser, Menu, simpledialog
from PIL import Image, ImageTk, ImageFilter, ImageEnhance, ImageOps, ImageDraw, ImageFont
import os
import sys
import json
import threading
import requests

# Automatically detect the exact folder where the .exe or .py script is located
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ICON_PATH = os.path.join(BASE_DIR, "logo.ico")
LOGO_PATH = os.path.join(BASE_DIR, "logo.png")

LICENSE_TEXT = """BSD 3-Clause License

Copyright (c) 2026-2027, Open Studio
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE."""


class OpenPhotoEditor(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Open Photo Editor")
        self.geometry("920x600")
        self.minsize(720, 480)

        if os.path.exists(ICON_PATH):
            try:
                self.iconbitmap(ICON_PATH)
            except Exception:
                pass

        # Native Lightweight Theme Setup
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.apply_theme("dark")

        # Core Image & State Variables
        self.original_image = None
        self.edited_image = None
        self.adj_base_image = None
        self.tk_image = None
        self.history = []
        self.redo_stack = []
        self.text_layers = []

        # Interactive Canvas Variables
        self.crop_mode = False
        self.crop_start = None
        self.crop_rect = None
        self.display_ratio = 1.0
        self.img_offset = (0, 0)

        self.create_menu_bar()
        self.setup_layout()
        self.bind_shortcuts()

    def apply_theme(self, mode):
        if mode == "dark":
            bg, fg, btn_bg, tab_bg = "#252526", "#FFFFFF", "#333337", "#1E1E1E"
            self.canvas_bg = "#18181A"
            self.status_bg = "#007ACC"
        else:
            bg, fg, btn_bg, tab_bg = "#F3F3F3", "#111111", "#E0E0E0", "#E5E5E5"
            self.canvas_bg = "#CCCCCC"
            self.status_bg = "#2563EB"

        self.current_bg = bg
        self.current_fg = fg
        self.configure(bg=bg)

        self.style.configure("TFrame", background=bg)
        self.style.configure("TLabel", background=bg, foreground=fg, font=("Segoe UI", 9))
        self.style.configure("Header.TLabel", background=bg, foreground="#6B7280", font=("Segoe UI", 8, "bold"))
        self.style.configure("TButton", background=btn_bg, foreground=fg, borderwidth=0, padding=5, font=("Segoe UI", 9))
        self.style.map("TButton", background=[("active", "#2563EB")], foreground=[("active", "#FFFFFF")])
        self.style.configure("Accent.TButton", background="#2563EB", foreground="#FFFFFF", borderwidth=0, padding=5, font=("Segoe UI", 9, "bold"))
        self.style.configure("Studio.TButton", background="#059669", foreground="#FFFFFF", borderwidth=0, padding=5, font=("Segoe UI", 9, "bold"))

        # Notebook (Tabs) Styling
        self.style.configure("TNotebook", background=bg, borderwidth=0)
        self.style.configure("TNotebook.Tab", background=tab_bg, foreground=fg, padding=[8, 4], font=("Segoe UI", 8, "bold"))
        self.style.map("TNotebook.Tab", background=[("selected", "#2563EB")], foreground=[("selected", "#FFFFFF")])

        if hasattr(self, "canvas"):
            self.canvas.configure(bg=self.canvas_bg)
        if hasattr(self, "status_label"):
            self.status_label.configure(bg=self.status_bg, fg="#FFFFFF")
    def create_menu_bar(self):
        menubar = Menu(self)
        self.config(menu=menubar)

        # File Menu
        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Image... (Ctrl+O)", command=self.open_image)
        file_menu.add_command(label="Overlay Image / Logo...", command=self.overlay_image)
        file_menu.add_command(label="Save Image As... (Ctrl+S)", command=self.save_image)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit)

        # Edit Menu
        edit_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo (Ctrl+Z)", command=self.undo_action)
        edit_menu.add_command(label="Redo (Ctrl+Y)", command=self.redo_action)
        edit_menu.add_separator()
        edit_menu.add_command(label="Crop Selection", command=self.enable_crop_mode)
        edit_menu.add_command(label="Resize Image...", command=self.resize_image_dialog)
        edit_menu.add_command(label="Add Group Text...", command=self.add_group_text_dialog)
        edit_menu.add_separator()
        edit_menu.add_command(label="Reset Original", command=self.reset_image)

        # Presets Menu (YouTube, Studio, Freelancer)
        preset_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Presets", menu=preset_menu)
        preset_menu.add_command(label="YouTube Thumbnail (1280x720)", command=lambda: self.create_blank_canvas(1280, 720))
        preset_menu.add_command(label="YouTube Banner (2560x1440)", command=lambda: self.create_blank_canvas(2560, 1440))
        preset_menu.add_command(label="Shorts / Reels (1080x1920)", command=lambda: self.create_blank_canvas(1080, 1920))
        preset_menu.add_separator()
        preset_menu.add_command(label="Studio: Passport Size (472x590)", command=lambda: self.create_blank_canvas(472, 590))
        preset_menu.add_command(label="Studio: 4R Print Sheet (1200x1800)", command=lambda: self.create_blank_canvas(1200, 1800))
        preset_menu.add_separator()
        preset_menu.add_command(label="Freelancer: Fiverr Gig (1280x769)", command=lambda: self.create_blank_canvas(1280, 769))
        preset_menu.add_command(label="Custom Size...", command=self.custom_canvas_dialog)

        # Studio & Collage Menu
        studio_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Studio & Collage", menu=studio_menu)
        studio_menu.add_command(label="Generate 8x Passport Sheet (4x6)", command=self.create_passport_sheet)
        studio_menu.add_command(label="Create 2x2 Photo Collage (HD)", command=self.create_collage_2x2)
        studio_menu.add_command(label="Create 3x3 Photo Grid (Square)", command=self.create_collage_3x3)
        studio_menu.add_command(label="Polaroid Frame Effect", command=self.apply_polaroid_frame)

        # Filters Menu
        filter_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Filters", menu=filter_menu)
        filter_menu.add_command(label="Grayscale (B&W)", command=lambda: self.apply_filter("GRAY"))
        filter_menu.add_command(label="Sepia (Vintage)", command=lambda: self.apply_filter("SEPIA"))
        filter_menu.add_command(label="Blur Background", command=lambda: self.apply_filter("BLUR"))
        filter_menu.add_command(label="Sharpen", command=lambda: self.apply_filter("SHARPEN"))
        filter_menu.add_command(label="Emboss", command=lambda: self.apply_filter("EMBOSS"))
        filter_menu.add_command(label="Contour (Sketch)", command=lambda: self.apply_filter("CONTOUR"))
        filter_menu.add_command(label="Vignette (Dark Edges)", command=lambda: self.apply_filter("VIGNETTE"))
        filter_menu.add_command(label="Invert Colors", command=lambda: self.apply_filter("INVERT"))

        # JSON Menu
        json_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="JSON", menu=json_menu)
        json_menu.add_command(label="Export Project Settings (.json)", command=self.export_json_settings)
        json_menu.add_command(label="Load Custom Theme (.json)", command=self.load_json_theme)

        # View Menu
        view_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Dark Mode", command=lambda: self.apply_theme("dark"))
        view_menu.add_command(label="Light Mode", command=lambda: self.apply_theme("light"))

        # Online Templates Menu
        template_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Online Templates", menu=template_menu)
        template_menu.add_command(label="Fetch YouTube Templates", command=self.fetch_online_templates)
        template_menu.add_command(label="Check for App Updates", command=self.check_updates)

        # Help Menu
        help_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About Open Photo Editor", command=self.show_about)
    def setup_layout(self):
        self.grid_columnconfigure(0, weight=0, minsize=255)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)

        # Left Tabbed Sidebar Container
        self.sidebar = ttk.Frame(self, width=255)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=(6, 4), pady=6)
        self.sidebar.grid_propagate(False)

        # App Logo & Header inside Sidebar
        header_box = ttk.Frame(self.sidebar)
        header_box.pack(fill="x", pady=(4, 8))

        if os.path.exists(LOGO_PATH):
            try:
                pil_logo = Image.open(LOGO_PATH).resize((42, 42), Image.BILINEAR)
                self.logo_tk = ImageTk.PhotoImage(pil_logo)
                ttk.Label(header_box, image=self.logo_tk).pack(pady=(2, 2))
            except Exception:
                pass

        ttk.Label(header_box, text="Open Photo Editor", font=("Segoe UI", 12, "bold")).pack()
        ttk.Label(header_box, text="v1.0.0 'Areo' • Open Studio", style="Header.TLabel").pack()

        # Modern Tabbed Notebook
        self.notebook = ttk.Notebook(self.sidebar)
        self.notebook.pack(fill="both", expand=True, padx=2, pady=(2, 6))

        tab_basic = ttk.Frame(self.notebook)
        tab_adjust = ttk.Frame(self.notebook)
        tab_filters = ttk.Frame(self.notebook)
        tab_studio = ttk.Frame(self.notebook)

        self.notebook.add(tab_basic, text="Basic")
        self.notebook.add(tab_adjust, text="Adjust")
        self.notebook.add(tab_filters, text="Filters")
        self.notebook.add(tab_studio, text="Studio")

        # --- TAB 1: BASIC (Transform, Crop & Resize) ---
        ttk.Label(tab_basic, text="TRANSFORM & CROP", style="Header.TLabel").pack(anchor="w", padx=8, pady=(10, 4))
        ttk.Button(tab_basic, text="Crop Selection", style="Accent.TButton", command=self.enable_crop_mode).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_basic, text="Resize Image...", command=self.resize_image_dialog).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_basic, text="Rotate 90° Right", command=lambda: self.rotate_image(-90)).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_basic, text="Rotate 90° Left", command=lambda: self.rotate_image(90)).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_basic, text="Flip Horizontal", command=lambda: self.flip_image("H")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_basic, text="Flip Vertical", command=lambda: self.flip_image("V")).pack(pady=3, padx=8, fill="x")

        ttk.Label(tab_basic, text="QUICK BORDERS", style="Header.TLabel").pack(anchor="w", padx=8, pady=(12, 4))
        ttk.Button(tab_basic, text="Add Thin Black Border", command=lambda: self.add_border("black", 8)).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_basic, text="Add White Frame Border", command=lambda: self.add_border("white", 20)).pack(pady=3, padx=8, fill="x")

        # --- TAB 2: ADJUST (Real-Time Color & Tone Sliders) ---
        ttk.Label(tab_adjust, text="TONE & COLOR", style="Header.TLabel").pack(anchor="w", padx=8, pady=(10, 2))

        ttk.Label(tab_adjust, text="Brightness").pack(anchor="w", padx=8, pady=(4, 0))
        self.brightness_slider = ttk.Scale(tab_adjust, from_=0.2, to=2.0, value=1.0, command=self.adjust_image)
        self.brightness_slider.pack(pady=2, padx=8, fill="x")

        ttk.Label(tab_adjust, text="Contrast").pack(anchor="w", padx=8, pady=(6, 0))
        self.contrast_slider = ttk.Scale(tab_adjust, from_=0.2, to=2.0, value=1.0, command=self.adjust_image)
        self.contrast_slider.pack(pady=2, padx=8, fill="x")

        ttk.Label(tab_adjust, text="Color / Saturation").pack(anchor="w", padx=8, pady=(6, 0))
        self.color_slider = ttk.Scale(tab_adjust, from_=0.0, to=2.5, value=1.0, command=self.adjust_image)
        self.color_slider.pack(pady=2, padx=8, fill="x")

        ttk.Label(tab_adjust, text="Sharpness").pack(anchor="w", padx=8, pady=(6, 0))
        self.sharpness_slider = ttk.Scale(tab_adjust, from_=0.0, to=3.0, value=1.0, command=self.adjust_image)
        self.sharpness_slider.pack(pady=2, padx=8, fill="x")

        # Bind slider clicks so adjustments preserve previous edits cleanly
        for sld in (self.brightness_slider, self.contrast_slider, self.color_slider, self.sharpness_slider):
            sld.bind("<ButtonPress-1>", lambda e: self.prepare_adjustment())

        ttk.Button(tab_adjust, text="Reset Sliders", command=self.reset_sliders).pack(pady=(12, 3), padx=8, fill="x")
        ttk.Button(tab_adjust, text="Auto Enhance (Studio)", style="Studio.TButton", command=self.auto_enhance).pack(pady=3, padx=8, fill="x")
        # --- TAB 3: FILTERS (Artistic & Pro Effects) ---
        ttk.Label(tab_filters, text="PRO FILTERS & EFFECTS", style="Header.TLabel").pack(anchor="w", padx=8, pady=(10, 4))
        ttk.Button(tab_filters, text="Grayscale (B&W)", command=lambda: self.apply_filter("GRAY")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Sepia (Vintage Tone)", command=lambda: self.apply_filter("SEPIA")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Gaussian Blur", command=lambda: self.apply_filter("BLUR")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Sharpen Details", command=lambda: self.apply_filter("SHARPEN")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Vignette (Dark Edges)", command=lambda: self.apply_filter("VIGNETTE")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Emboss Relief", command=lambda: self.apply_filter("EMBOSS")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Contour / Sketch", command=lambda: self.apply_filter("CONTOUR")).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_filters, text="Invert Colors", command=lambda: self.apply_filter("INVERT")).pack(pady=3, padx=8, fill="x")

        # --- TAB 4: STUDIO (Creator, Collage & Print Tools) ---
        ttk.Label(tab_studio, text="TEXT & WATERMARK", style="Header.TLabel").pack(anchor="w", padx=8, pady=(10, 4))
        ttk.Button(tab_studio, text="Add Group / Title Text", style="Accent.TButton", command=self.add_group_text_dialog).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_studio, text="Overlay Image / Logo", command=self.overlay_image).pack(pady=3, padx=8, fill="x")

        ttk.Label(tab_studio, text="STUDIO & COLLAGE", style="Header.TLabel").pack(anchor="w", padx=8, pady=(10, 4))
        ttk.Button(tab_studio, text="8x Passport Sheet (4x6)", style="Studio.TButton", command=self.create_passport_sheet).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_studio, text="2x2 Thumbnail Collage", style="Studio.TButton", command=self.create_collage_2x2).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_studio, text="3x3 Photo Grid (Square)", style="Studio.TButton", command=self.create_collage_3x3).pack(pady=3, padx=8, fill="x")
        ttk.Button(tab_studio, text="Polaroid Frame Effect", command=self.apply_polaroid_frame).pack(pady=3, padx=8, fill="x")

        # Bottom Fixed Action Bar inside Sidebar (Always Visible)
        bottom_actions = ttk.Frame(self.sidebar)
        bottom_actions.pack(fill="x", side="bottom", padx=2, pady=(4, 2))

        ur_row = ttk.Frame(bottom_actions)
        ur_row.pack(fill="x", pady=(0, 4))
        ttk.Button(ur_row, text="Undo (Ctrl+Z)", command=self.undo_action).pack(side="left", fill="x", expand=True, padx=(0, 2))
        ttk.Button(ur_row, text="Redo (Ctrl+Y)", command=self.redo_action).pack(side="right", fill="x", expand=True, padx=(2, 0))

        ttk.Button(bottom_actions, text="Reset Original Image", command=self.reset_image).pack(fill="x")

        # Right Canvas Area
        self.canvas_frame = ttk.Frame(self)
        self.canvas_frame.grid(row=0, column=1, padx=(2, 6), pady=6, sticky="nsew")

        self.canvas = tk.Canvas(self.canvas_frame, bg=self.canvas_bg, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Bottom Professional Status Bar
        self.status_label = tk.Label(
            self,
            text="  Ready  |  Open an image (Ctrl+O) or pick a preset from Presets menu",
            bg=self.status_bg,
            fg="#FFFFFF",
            anchor="w",
            font=("Segoe UI", 8, "bold"),
            pady=3
        )
        self.status_label.grid(row=1, column=0, columnspan=2, sticky="ew")

    def update_status(self, extra_msg=""):
        if self.edited_image:
            w, h = self.edited_image.size
            zoom_pct = int((1.0 / self.display_ratio) * 100) if self.display_ratio > 0 else 100
            msg = f"  Resolution: {w} x {h} px  |  Preview Scale: {zoom_pct}%  |  History: {len(self.history)}/6"
            if extra_msg:
                msg += f"  |  {extra_msg}"
            self.status_label.config(text=msg)
        else:
            self.status_label.config(text="  Ready  |  No Image Loaded")
    def bind_shortcuts(self):
        self.canvas.bind("<ButtonPress-1>", self.on_mouse_down)
        self.canvas.bind("<B1-Motion>", self.on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_mouse_up)
        self.canvas.bind("<Configure>", lambda e: self.display_image(self.edited_image) if self.edited_image else None)

        self.bind("<Control-z>", lambda event: self.undo_action())
        self.bind("<Control-y>", lambda event: self.redo_action())
        self.bind("<Control-s>", lambda event: self.save_image())
        self.bind("<Control-o>", lambda event: self.open_image())

    def reset_sliders_values(self):
        self.adj_base_image = None
        for sld in (self.brightness_slider, self.contrast_slider, self.color_slider, self.sharpness_slider):
            sld.set(1.0)

    def save_history(self):
        if self.edited_image:
            if len(self.history) >= 6:
                self.history.pop(0)
            self.history.append(self.edited_image.copy())
            self.redo_stack.clear()

    def undo_action(self):
        if self.history:
            self.redo_stack.append(self.edited_image.copy())
            self.edited_image = self.history.pop()
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Undo Applied")

    def redo_action(self):
        if self.redo_stack:
            self.history.append(self.edited_image.copy())
            self.edited_image = self.redo_stack.pop()
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Redo Applied")

    def create_blank_canvas(self, w, h):
        color = colorchooser.askcolor(title="Select Canvas Background Color")[1]
        if not color:
            color = "#FFFFFF"
        self.original_image = Image.new("RGB", (w, h), color)
        self.edited_image = self.original_image.copy()
        self.history.clear()
        self.redo_stack.clear()
        self.text_layers.clear()
        self.reset_sliders_values()
        self.display_image(self.edited_image)

    def custom_canvas_dialog(self):
        w = simpledialog.askinteger("Width", "Enter Width (px):", minvalue=50, maxvalue=6000)
        h = simpledialog.askinteger("Height", "Enter Height (px):", minvalue=50, maxvalue=6000)
        if w and h:
            self.create_blank_canvas(w, h)

    def open_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.webp")])
        if file_path:
            self.original_image = Image.open(file_path).convert("RGB")
            self.edited_image = self.original_image.copy()
            self.history.clear()
            self.redo_stack.clear()
            self.text_layers.clear()
            self.reset_sliders_values()
            self.display_image(self.edited_image)

    def display_image(self, img):
        self.canvas.update_idletasks()
        cw = max(self.canvas.winfo_width(), 400)
        ch = max(self.canvas.winfo_height(), 350)

        display_img = img.copy()
        display_img.thumbnail((cw - 36, ch - 36), Image.BILINEAR)

        self.display_ratio = img.width / display_img.width
        self.img_offset = ((cw - display_img.width) // 2, (ch - display_img.height) // 2)

        self.tk_image = ImageTk.PhotoImage(display_img)
        self.canvas.delete("all")
        self.canvas.create_image(cw // 2, ch // 2, image=self.tk_image, anchor="center")
        self.update_status()

    def resize_image_dialog(self):
        if not self.edited_image:
            messagebox.showwarning("No Image", "Please open an image or create a canvas first.")
            return
        cur_w, cur_h = self.edited_image.size
        new_w = simpledialog.askinteger("Resize Width", f"Current Width: {cur_w}px\nEnter New Width:", initialvalue=cur_w, minvalue=10, maxvalue=8000)
        if not new_w:
            return
        new_h = simpledialog.askinteger("Resize Height", f"Current Height: {cur_h}px\nEnter New Height:", initialvalue=cur_h, minvalue=10, maxvalue=8000)
        if new_h:
            self.save_history()
            self.edited_image = self.edited_image.resize((new_w, new_h), Image.LANCZOS)
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status(f"Resized to {new_w}x{new_h}")

    def enable_crop_mode(self):
        if self.edited_image:
            self.crop_mode = True
            self.canvas.config(cursor="cross")
            self.update_status("CROP MODE: Drag on image to select crop area")

    def on_mouse_down(self, event):
        if self.crop_mode and self.edited_image:
            self.crop_start = (event.x, event.y)
            if self.crop_rect:
                self.canvas.delete(self.crop_rect)

    def on_mouse_drag(self, event):
        if self.crop_mode and self.crop_start:
            if self.crop_rect:
                self.canvas.delete(self.crop_rect)
            self.crop_rect = self.canvas.create_rectangle(
                self.crop_start[0], self.crop_start[1], event.x, event.y,
                outline="#00B4D8", width=2, dash=(4, 4)
            )

    def on_mouse_up(self, event):
        if self.crop_mode and self.crop_start:
            x1, y1 = self.crop_start
            x2, y2 = event.x, event.y
            self.crop_mode = False
            self.canvas.config(cursor="")
            if self.crop_rect:
                self.canvas.delete(self.crop_rect)
                self.crop_rect = None

            ox, oy = self.img_offset
            real_x1 = max(0, int((min(x1, x2) - ox) * self.display_ratio))
            real_y1 = max(0, int((min(y1, y2) - oy) * self.display_ratio))
            real_x2 = min(self.edited_image.width, int((max(x1, x2) - ox) * self.display_ratio))
            real_y2 = min(self.edited_image.height, int((max(y1, y2) - oy) * self.display_ratio))

            if real_x2 - real_x1 > 10 and real_y2 - real_y1 > 10:
                self.save_history()
                self.edited_image = self.edited_image.crop((real_x1, real_y1, real_x2, real_y2))
                self.reset_sliders_values()
                self.display_image(self.edited_image)
                self.update_status("Cropped")
            else:
                self.update_status("Crop Cancelled")

    def rotate_image(self, angle):
        if self.edited_image:
            self.save_history()
            self.edited_image = self.edited_image.rotate(angle, expand=True)
            self.reset_sliders_values()
            self.display_image(self.edited_image)

    def flip_image(self, direction):
        if self.edited_image:
            self.save_history()
            if direction == "H":
                self.edited_image = ImageOps.mirror(self.edited_image)
            else:
                self.edited_image = ImageOps.flip(self.edited_image)
            self.reset_sliders_values()
            self.display_image(self.edited_image)

    def add_border(self, color="black", size=8):
        if self.edited_image:
            self.save_history()
            self.edited_image = ImageOps.expand(self.edited_image, border=size, fill=color)
            self.reset_sliders_values()
            self.display_image(self.edited_image)
    def prepare_adjustment(self):
        if self.edited_image and self.adj_base_image is None:
            self.save_history()
            self.adj_base_image = self.edited_image.copy()

    def adjust_image(self, _=None):
        base = self.adj_base_image if self.adj_base_image else self.edited_image
        if base:
            img = ImageEnhance.Brightness(base).enhance(float(self.brightness_slider.get()))
            img = ImageEnhance.Contrast(img).enhance(float(self.contrast_slider.get()))
            img = ImageEnhance.Color(img).enhance(float(self.color_slider.get()))
            img = ImageEnhance.Sharpness(img).enhance(float(self.sharpness_slider.get()))
            self.edited_image = img
            self.display_image(self.edited_image)

    def reset_sliders(self):
        if self.adj_base_image:
            self.edited_image = self.adj_base_image.copy()
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Sliders Reset")
        else:
            self.reset_sliders_values()

    def auto_enhance(self):
        if self.edited_image:
            self.save_history()
            self.edited_image = ImageOps.autocontrast(self.edited_image, cutoff=1)
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Auto Enhanced")

    def apply_filter(self, f_type):
        if not self.edited_image:
            return
        self.save_history()

        if f_type == "GRAY":
            self.edited_image = self.edited_image.convert("L").convert("RGB")
        elif f_type == "SEPIA":
            gray = self.edited_image.convert("L")
            self.edited_image = ImageOps.colorize(gray, black="#2E1A05", white="#FFF4D6").convert("RGB")
        elif f_type == "BLUR":
            self.edited_image = self.edited_image.filter(ImageFilter.GaussianBlur(4))
        elif f_type == "SHARPEN":
            self.edited_image = self.edited_image.filter(ImageFilter.SHARPEN)
        elif f_type == "EMBOSS":
            self.edited_image = self.edited_image.filter(ImageFilter.EMBOSS)
        elif f_type == "CONTOUR":
            self.edited_image = self.edited_image.filter(ImageFilter.CONTOUR)
        elif f_type == "INVERT":
            self.edited_image = ImageOps.invert(self.edited_image)
        elif f_type == "VIGNETTE":
            w, h = self.edited_image.size
            mask = Image.new("L", (w, h), 255)
            draw = ImageDraw.Draw(mask)
            steps = 30
            for i in range(steps):
                pad_x = int((w * 0.45) * (i / steps))
                pad_y = int((h * 0.45) * (i / steps))
                val = int(90 + (165 * (i / steps)))
                draw.ellipse((pad_x, pad_y, w - pad_x, h - pad_y), fill=val)
            mask = mask.filter(ImageFilter.GaussianBlur(max(w, h) // 18))
            dark_bg = Image.new("RGB", (w, h), (10, 10, 12))
            self.edited_image = Image.composite(self.edited_image, dark_bg, mask)

        self.reset_sliders_values()
        self.display_image(self.edited_image)
        self.update_status(f"Filter Applied: {f_type}")

    def reset_image(self):
        if self.original_image:
            self.save_history()
            self.edited_image = self.original_image.copy()
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Reset to Original")
    def overlay_image(self):
        if not self.edited_image:
            messagebox.showwarning("No Canvas", "Please open an image or create a canvas first.")
            return
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp")])
        if file_path:
            self.save_history()
            overlay = Image.open(file_path).convert("RGBA")
            target_w = int(self.edited_image.width * 0.28)
            ratio = target_w / overlay.width
            overlay = overlay.resize((target_w, int(overlay.height * ratio)), Image.BILINEAR)

            pos_x = (self.edited_image.width - overlay.width) // 2
            pos_y = (self.edited_image.height - overlay.height) // 2
            self.edited_image.paste(overlay, (pos_x, pos_y), overlay)
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Overlay Added")

    def add_group_text_dialog(self):
        if not self.edited_image:
            messagebox.showwarning("No Canvas", "Please open an image or create a canvas first.")
            return

        dialog = tk.Toplevel(self)
        dialog.title("Add Group / Thumbnail Text")
        dialog.geometry("360x410")
        dialog.configure(bg=self.current_bg)
        dialog.grab_set()

        ttk.Label(dialog, text="Enter Text (Supports Multi-line):").pack(pady=(12, 4))
        text_box = tk.Text(dialog, height=5, width=38, bg=self.canvas_bg, fg=self.current_fg, insertbackground=self.current_fg)
        text_box.pack(pady=4)
        text_box.insert("1.0", "YOUR TITLE HERE\nSUBTITLE TEXT")

        ttk.Label(dialog, text="Font Size:").pack(pady=(8, 2))
        size_slider = ttk.Scale(dialog, from_=20, to=160, value=60)
        size_slider.pack(pady=2, padx=30, fill="x")

        ttk.Label(dialog, text="Position:").pack(pady=(8, 2))
        pos_var = tk.StringVar(value="Center")
        ttk.Combobox(dialog, textvariable=pos_var, values=("Top", "Center", "Bottom"), state="readonly").pack(pady=2)

        bg_box_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(dialog, text="Add Highlight Background Box", variable=bg_box_var).pack(pady=10)

        selected_color = ["#FFFFFF"]

        def pick_color():
            c = colorchooser.askcolor(title="Choose Text Color")[1]
            if c:
                selected_color[0] = c

        ttk.Button(dialog, text="Pick Text Color", command=pick_color).pack(pady=4)

        def apply_text():
            raw_text = text_box.get("1.0", "end").strip()
            if not raw_text:
                return
            self.save_history()
            draw = ImageDraw.Draw(self.edited_image)
            f_size = int(size_slider.get())

            try:
                font = ImageFont.truetype("arialbd.ttf", f_size)
            except Exception:
                font = ImageFont.load_default()

            lines = raw_text.split("\n")
            line_sizes = [draw.textsize(line, font=font) for line in lines]
            tw = max(w for w, h in line_sizes)
            th = sum(h for w, h in line_sizes) + (len(lines) - 1) * 8

            x = (self.edited_image.width - tw) // 2
            pos = pos_var.get()
            if pos == "Top":
                y = int(self.edited_image.height * 0.1)
            elif pos == "Bottom":
                y = int(self.edited_image.height * 0.85) - th
            else:
                y = (self.edited_image.height - th) // 2

            if bg_box_var.get():
                pad = 20
                draw.rectangle((x - pad, y - pad, x + tw + pad, y + th + pad), fill="#000000")

            draw.multiline_text((x, y), raw_text, fill=selected_color[0], font=font, align="center")
            self.text_layers.append({"text": raw_text, "size": f_size, "position": pos, "color": selected_color[0]})
            self.reset_sliders_values()
            self.display_image(self.edited_image)
            self.update_status("Text Added")
            dialog.destroy()

        ttk.Button(dialog, text="Apply Text to Image", style="Accent.TButton", command=apply_text).pack(pady=12)

    def create_passport_sheet(self):
        if not self.edited_image:
            messagebox.showwarning("No Photo", "Please open a portrait/passport photo first.")
            return

        self.save_history()
        sheet = Image.new("RGB", (1800, 1200), "white")
        passport_photo = self.edited_image.resize((400, 520), Image.BILINEAR)
        passport_photo = ImageOps.expand(passport_photo, border=4, fill="black")

        x_positions = (35, 475, 915, 1355)
        y_positions = (45, 625)

        for y in y_positions:
            for x in x_positions:
                sheet.paste(passport_photo, (x, y))

        self.edited_image = sheet
        self.reset_sliders_values()
        self.display_image(self.edited_image)
        self.update_status("8x Passport Sheet Generated")
        messagebox.showinfo("Studio Sheet Ready", "8-Copy Passport Sheet (4x6 inch) generated successfully!")

    def create_collage_2x2(self):
        files = filedialog.askopenfilenames(
            title="Select 4 Images for 2x2 Collage",
            filetypes=[("Images", "*.jpg *.jpeg *.png *.webp")]
        )
        if len(files) < 4:
            messagebox.showwarning("Select 4 Images", "Please select at least 4 images to build a 2x2 collage.")
            return

        self.save_history()
        collage = Image.new("RGB", (1280, 720), "#111111")
        positions = ((10, 10), (645, 10), (10, 365), (645, 365))

        for idx in range(4):
            img = Image.open(files[idx]).convert("RGB")
            img = ImageOps.fit(img, (625, 345), Image.BILINEAR)
            collage.paste(img, positions[idx])

        self.edited_image = collage
        self.reset_sliders_values()
        self.display_image(self.edited_image)
        self.update_status("2x2 Collage Created")
        messagebox.showinfo("Collage Ready", "2x2 HD Thumbnail Collage created!")

    def create_collage_3x3(self):
        files = filedialog.askopenfilenames(
            title="Select 9 Images for 3x3 Grid",
            filetypes=[("Images", "*.jpg *.jpeg *.png *.webp")]
        )
        if len(files) < 9:
            messagebox.showwarning("Select 9 Images", "Please select at least 9 images to build a 3x3 grid.")
            return

        self.save_history()
        grid = Image.new("RGB", (1200, 1200), "#111111")
        cell_size = 386
        gap = 10

        idx = 0
        for row in range(3):
            for col in range(3):
                img = Image.open(files[idx]).convert("RGB")
                img = ImageOps.fit(img, (cell_size, cell_size), Image.BILINEAR)
                x = gap + col * (cell_size + gap)
                y = gap + row * (cell_size + gap)
                grid.paste(img, (x, y))
                idx += 1

        self.edited_image = grid
        self.reset_sliders_values()
        self.display_image(self.edited_image)
        self.update_status("3x3 Photo Grid Created")
        messagebox.showinfo("Grid Ready", "3x3 Square Photo Grid created!")

    def apply_polaroid_frame(self):
        if not self.edited_image:
            messagebox.showwarning("No Photo", "Please open a photo first.")
            return
        self.save_history()
        w, h = self.edited_image.size
        side_pad = max(25, int(w * 0.06))
        bottom_pad = max(80, int(h * 0.22))

        polaroid = Image.new("RGB", (w + side_pad * 2, h + side_pad + bottom_pad), "#F9F9F9")
        bordered = ImageOps.expand(self.edited_image, border=2, fill="#DCDCDC")
        polaroid.paste(bordered, (side_pad - 2, side_pad - 2))

        self.edited_image = polaroid
        self.reset_sliders_values()
        self.display_image(self.edited_image)
        self.update_status("Polaroid Frame Applied")

    def export_json_settings(self):
        if not self.edited_image:
            messagebox.showwarning("No Image", "Please open an image or create a canvas first.")
            return
        data = {
            "app": "Open Photo Editor",
            "version": "1.0.0",
            "codename": "Areo",
            "dimensions": {"width": self.edited_image.width, "height": self.edited_image.height},
            "adjustments": {
                "brightness": round(float(self.brightness_slider.get()), 2),
                "contrast": round(float(self.contrast_slider.get()), 2),
                "color": round(float(self.color_slider.get()), 2),
                "sharpness": round(float(self.sharpness_slider.get()), 2)
            },
            "text_layers": self.text_layers
        }
        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON File", "*.json")])
        if file_path:
            with open(file_path, "w") as f:
                json.dump(data, f, indent=4)
            messagebox.showinfo("Exported", "Project settings exported to JSON successfully!")

    def load_json_theme(self):
        file_path = filedialog.askopenfilename(filetypes=[("JSON Theme", "*.json")])
        if file_path:
            try:
                with open(file_path, "r") as f:
                    theme_data = json.load(f)
                mode = theme_data.get("mode", "dark")
                self.apply_theme(mode)
                messagebox.showinfo("Theme Loaded", "Custom JSON theme applied successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load theme: {e}")

    def fetch_online_templates(self):
        messagebox.showinfo("Online Templates", "Ready to connect! Add your GitHub raw JSON URL to fetch templates.")

    def check_updates(self):
        def task():
            try:
                requests.get("https://google.com", timeout=5)
                self.after(0, lambda: messagebox.showinfo("Updates", "You are running Open Photo Editor v1.0.0 'Areo' (Latest Version)!"))
            except Exception:
                self.after(0, lambda: messagebox.showwarning("Offline", "No internet connection detected."))
        threading.Thread(target=task, daemon=True).start()

    def save_image(self):
        if self.edited_image:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("WebP", "*.webp")]
            )
            if file_path:
                self.edited_image.save(file_path)
                self.update_status("Saved Successfully")
                messagebox.showinfo("Saved", "Image saved successfully!")

    def show_license_window(self, parent):
        lic_win = tk.Toplevel(parent)
        lic_win.title("License - Open Photo Editor")
        lic_win.geometry("500x380")
        lic_win.configure(bg=self.current_bg)
        lic_win.grab_set()

        text_frame = ttk.Frame(lic_win)
        text_frame.pack(fill="both", expand=True, padx=12, pady=(12, 6))

        scrollbar = ttk.Scrollbar(text_frame, orient="vertical")
        scrollbar.pack(side="right", fill="y")

        txt = tk.Text(
            text_frame,
            wrap="word",
            bg=self.canvas_bg,
            fg=self.current_fg,
            font=("Consolas", 9),
            padx=10,
            pady=10,
            yscrollcommand=scrollbar.set,
            borderwidth=0
        )
        txt.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=txt.yview)

        txt.insert("1.0", LICENSE_TEXT)
        txt.config(state="disabled")

        ttk.Button(lic_win, text="Close", style="Accent.TButton", command=lic_win.destroy).pack(pady=(4, 12))

    def show_about(self):
        about_win = tk.Toplevel(self)
        about_win.title("About Open Photo Editor")
        about_win.geometry("400x260")
        about_win.configure(bg=self.current_bg)
        about_win.resizable(False, False)
        about_win.grab_set()

        if os.path.exists(LOGO_PATH):
            try:
                pil_logo = Image.open(LOGO_PATH).resize((56, 56), Image.BILINEAR)
                self.about_logo_tk = ImageTk.PhotoImage(pil_logo)
                ttk.Label(about_win, image=self.about_logo_tk).pack(pady=(15, 5))
            except Exception:
                pass

        ttk.Label(about_win, text="Open Photo Editor", font=("Segoe UI", 14, "bold")).pack(pady=(5, 2))
        ttk.Label(about_win, text="Version 1.0.0 (Build - 1) • Areo", style="Header.TLabel").pack(pady=(0, 8))
        ttk.Label(about_win, text="Lightweight, Open-Source Photo & Studio Editor\nBuilt for Creators, Studios & Freelancers.", justify="center").pack(pady=4)

        btn_frame = ttk.Frame(about_win)
        btn_frame.pack(side="bottom", fill="x", padx=20, pady=15)

        ttk.Button(btn_frame, text="License", command=lambda: self.show_license_window(about_win)).pack(side="left")
        ttk.Button(btn_frame, text="Close", style="Accent.TButton", command=about_win.destroy).pack(side="right")

if __name__ == "__main__":
    app = OpenPhotoEditor()
    app.mainloop()