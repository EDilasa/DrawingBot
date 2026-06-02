import tkinter as tk
from tkinter import messagebox, Scale, HORIZONTAL, Listbox, SINGLE, Frame, Canvas
import pyautogui
from PIL import Image, ImageTk
import cv2
import numpy as np
import threading
import time
import os
from collections import Counter
from pynput import keyboard

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0  

# Renk paleti
COLORS = {
    "bg": "#1a1a2e",           # Koyu arka plan
    "bg_light": "#16213e",     # Açık arka plan
    "primary": "#4361ee",      # Mavi
    "secondary": "#f72585",    # Pembe/Mor
    "accent": "#ff7b00",       # Turuncu
    "text": "#ffffff",         # Beyaz metin
    "text_dim": "#a0a0a0",     # Soluk metin
    "success": "#4ade80",      # Yeşil
    "danger": "#ef4444",       # Kırmızı
}

# Dil sözlükleri
LANGUAGES = {
    "tr": {
        "title": "Çizim Botu",
        "select_image": "📷 Resmi Seç",
        "select_area": "🎯 Alanı Seç",
        "speed": "Hız:",
        "size": "Boyut:",
        "colors": "Renk:",
        "color_list": "Renkler (çift tıkla başlat):",
        "analyze": "🔍 Analiz Et",
        "draw_color": "🎨 Çiz (3sn)",
        "stop": "⏹ DURDUR",
        "status_default": "ESC = Durdur",
        "stopped_esc": "ESC ile durduruldu!",
        "stopped": "Durduruldu!",
        "warning": "Uyarı",
        "select_first": "Önce resmi ve çizim alanını seçin!",
        "select_color": "Bir renk seçin!",
        "image_selected": "Resim: {}x{}",
        "target_selected": "Hedef: {}x{}",
        "colors_found": "{} renk bulundu",
        "drawing": "Çiziliyor: {}/{} piksel",
        "starting_in": "RGB({},{},{}) - {}sn sonra...",
        "color_done": "Renk #{} tamamlandı!",
        "success": "Başarılı",
        "lang_btn": "🌐 EN"
    },
    "en": {
        "title": "Drawing Bot",
        "select_image": "📷 Select Image",
        "select_area": "🎯 Select Area",
        "speed": "Speed:",
        "size": "Size:",
        "colors": "Colors:",
        "color_list": "Colors (double-click to start):",
        "analyze": "🔍 Analyze",
        "draw_color": "🎨 Draw (3sec)",
        "stop": "⏹ STOP",
        "status_default": "ESC = Stop",
        "stopped_esc": "Stopped by ESC!",
        "stopped": "Stopped!",
        "warning": "Warning",
        "select_first": "Select image and drawing area first!",
        "select_color": "Select a color!",
        "image_selected": "Image: {}x{}",
        "target_selected": "Target: {}x{}",
        "colors_found": "{} colors found",
        "drawing": "Drawing: {}/{} pixels",
        "starting_in": "RGB({},{},{}) - {}sec...",
        "color_done": "Color #{} completed!",
        "success": "Success",
        "lang_btn": "🌐 TR"
    }
}

class AutoPainter:
    def __init__(self, root):
        self.root = root
        self.lang = "tr"
        self.root.title(LANGUAGES[self.lang]["title"])
        self.root.geometry("450x580")
        self.root.attributes("-topmost", True)
        self.root.configure(bg=COLORS["bg"])
        self.root.resizable(False, False)
        
        # Logo yükle
        self.logo_image = None
        script_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(script_dir, "logo.png")
        if os.path.exists(logo_path):
            try:
                logo = Image.open(logo_path)
                # Pencere ikonu için
                icon = logo.resize((32, 32), Image.Resampling.LANCZOS)
                self.icon_image = ImageTk.PhotoImage(icon)
                self.root.iconphoto(True, self.icon_image)
                # UI için logo
                logo = logo.resize((50, 50), Image.Resampling.LANCZOS)
                self.logo_image = ImageTk.PhotoImage(logo)
            except:
                pass
        
        # === HEADER ===
        header_frame = Frame(root, bg=COLORS["bg"])
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Logo ve başlık (sol)
        title_frame = Frame(header_frame, bg=COLORS["bg"])
        title_frame.pack(side=tk.LEFT)
        
        if self.logo_image:
            logo_label = tk.Label(title_frame, image=self.logo_image, bg=COLORS["bg"])
            logo_label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.title_label = tk.Label(title_frame, text="Çizim Botu", font=("Segoe UI", 18, "bold"), 
                                     fg=COLORS["text"], bg=COLORS["bg"])
        self.title_label.pack(side=tk.LEFT)
        
        # Dil butonu (sağ üst)
        self.btn_lang = tk.Button(header_frame, text=LANGUAGES[self.lang]["lang_btn"], 
                                   command=self.toggle_language, font=("Segoe UI", 8),
                                   bg=COLORS["bg_light"], fg=COLORS["text_dim"], 
                                   relief="flat", cursor="hand2", padx=8, pady=2)
        self.btn_lang.pack(side=tk.RIGHT)
        
        # === ANA BUTONLAR ===
        btn_frame = Frame(root, bg=COLORS["bg"])
        btn_frame.pack(pady=10)
        
        self.btn_select = tk.Button(btn_frame, text=LANGUAGES[self.lang]["select_image"], 
                                     command=self.start_selection, font=("Segoe UI", 10, "bold"),
                                     bg=COLORS["primary"], fg=COLORS["text"], 
                                     relief="flat", cursor="hand2", padx=15, pady=8)
        self.btn_select.pack(side=tk.LEFT, padx=5)
        
        self.btn_target = tk.Button(btn_frame, text=LANGUAGES[self.lang]["select_area"], 
                                     command=self.select_target_area, font=("Segoe UI", 10, "bold"),
                                     bg=COLORS["secondary"], fg=COLORS["text"], 
                                     relief="flat", cursor="hand2", padx=15, pady=8, state=tk.DISABLED)
        self.btn_target.pack(side=tk.LEFT, padx=5)
        
        # === AYARLAR ===
        settings_frame = Frame(root, bg=COLORS["bg_light"], padx=15, pady=10)
        settings_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Hız
        speed_frame = Frame(settings_frame, bg=COLORS["bg_light"])
        speed_frame.pack(side=tk.LEFT, expand=True)
        self.lbl_speed = tk.Label(speed_frame, text=LANGUAGES[self.lang]["speed"], 
                                   fg=COLORS["text_dim"], bg=COLORS["bg_light"], font=("Segoe UI", 9))
        self.lbl_speed.pack()
        self.speed_scale = Scale(speed_frame, from_=0, to=500, orient=HORIZONTAL, length=80,
                                  bg=COLORS["bg_light"], fg=COLORS["text"], highlightthickness=0,
                                  troughcolor=COLORS["bg"], activebackground=COLORS["accent"])
        self.speed_scale.set(50)
        self.speed_scale.pack()
        
        # Boyut
        size_frame = Frame(settings_frame, bg=COLORS["bg_light"])
        size_frame.pack(side=tk.LEFT, expand=True)
        self.lbl_size = tk.Label(size_frame, text=LANGUAGES[self.lang]["size"], 
                                  fg=COLORS["text_dim"], bg=COLORS["bg_light"], font=("Segoe UI", 9))
        self.lbl_size.pack()
        self.size_scale = Scale(size_frame, from_=30, to=300, orient=HORIZONTAL, length=80,
                                 bg=COLORS["bg_light"], fg=COLORS["text"], highlightthickness=0,
                                 troughcolor=COLORS["bg"], activebackground=COLORS["accent"])
        self.size_scale.set(100)
        self.size_scale.pack()
        
        # Renk sayısı
        color_frame_settings = Frame(settings_frame, bg=COLORS["bg_light"])
        color_frame_settings.pack(side=tk.LEFT, expand=True)
        self.lbl_colors = tk.Label(color_frame_settings, text=LANGUAGES[self.lang]["colors"], 
                                    fg=COLORS["text_dim"], bg=COLORS["bg_light"], font=("Segoe UI", 9))
        self.lbl_colors.pack()
        self.color_scale = Scale(color_frame_settings, from_=4, to=128, orient=HORIZONTAL, length=80,
                                  bg=COLORS["bg_light"], fg=COLORS["text"], highlightthickness=0,
                                  troughcolor=COLORS["bg"], activebackground=COLORS["accent"])
        self.color_scale.set(12)
        self.color_scale.pack()
        
        # === ÖNİZLEME VE RENK LİSTESİ ===
        preview_frame = Frame(root, bg=COLORS["bg"])
        preview_frame.pack(pady=10, fill=tk.BOTH, expand=True, padx=10)
        
        # Önizleme canvas
        preview_left = Frame(preview_frame, bg=COLORS["bg"])
        preview_left.pack(side=tk.LEFT, padx=5)
        
        self.preview_canvas = Canvas(preview_left, width=150, height=150, 
                                      bg=COLORS["bg_light"], highlightthickness=2,
                                      highlightbackground=COLORS["primary"])
        self.preview_canvas.pack()
        
        # Renk listesi
        color_frame = Frame(preview_frame, bg=COLORS["bg"])
        color_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.lbl_color_list = tk.Label(color_frame, text=LANGUAGES[self.lang]["color_list"],
                                        fg=COLORS["text_dim"], bg=COLORS["bg"], font=("Segoe UI", 9))
        self.lbl_color_list.pack()
        
        self.color_listbox = Listbox(color_frame, height=7, width=22, selectmode=SINGLE,
                                      bg=COLORS["bg_light"], fg=COLORS["text"], 
                                      selectbackground=COLORS["primary"], selectforeground=COLORS["text"],
                                      font=("Consolas", 9), relief="flat", highlightthickness=1,
                                      highlightbackground=COLORS["secondary"])
        self.color_listbox.pack(fill=tk.BOTH, expand=True)
        self.color_listbox.bind('<Double-Button-1>', self.on_color_double_click)
        self.color_listbox.bind('<<ListboxSelect>>', self.on_color_select)
        
        # Renk önizleme kutusu
        self.color_preview = Canvas(color_frame, width=200, height=30, 
                                     bg=COLORS["bg_light"], highlightthickness=1,
                                     highlightbackground=COLORS["accent"])
        self.color_preview.pack(pady=5)
        
        # === ALT BUTONLAR ===
        bottom_frame = Frame(root, bg=COLORS["bg"])
        bottom_frame.pack(pady=10)
        
        self.btn_analyze = tk.Button(bottom_frame, text=LANGUAGES[self.lang]["analyze"], 
                                      command=self.analyze_colors, font=("Segoe UI", 9, "bold"),
                                      bg=COLORS["accent"], fg=COLORS["text"], 
                                      relief="flat", cursor="hand2", padx=12, pady=6, state=tk.DISABLED)
        self.btn_analyze.pack(side=tk.LEFT, padx=3)
        
        self.btn_draw_color = tk.Button(bottom_frame, text=LANGUAGES[self.lang]["draw_color"], 
                                         command=self.draw_selected_color, font=("Segoe UI", 9, "bold"),
                                         bg=COLORS["success"], fg=COLORS["bg"], 
                                         relief="flat", cursor="hand2", padx=12, pady=6, state=tk.DISABLED)
        self.btn_draw_color.pack(side=tk.LEFT, padx=3)
        
        self.btn_stop = tk.Button(bottom_frame, text=LANGUAGES[self.lang]["stop"], 
                                   command=self.stop_drawing, font=("Segoe UI", 9, "bold"),
                                   bg=COLORS["danger"], fg=COLORS["text"], 
                                   relief="flat", cursor="hand2", padx=12, pady=6, state=tk.DISABLED)
        self.btn_stop.pack(side=tk.LEFT, padx=3)
        
        # === STATUS BAR ===
        self.status_label = tk.Label(root, text=LANGUAGES[self.lang]["status_default"], 
                                      fg=COLORS["accent"], bg=COLORS["bg"], font=("Segoe UI", 10))
        self.status_label.pack(pady=5)
        
        # ESC tuşu dinleyici
        self.keyboard_listener = keyboard.Listener(on_press=self.on_key_press)
        self.keyboard_listener.start()
        
        self.snipping_window = None
        self.cropped_image = None
        self.quantized_image = None
        self.drawing = False
        self.colors = []
        self.drawn_colors = set()
        
        # Seçim koordinatları
        self.start_x = None
        self.start_y = None
        self.end_x = None
        self.end_y = None
        
        # Hedef çizim alanı
        self.target_x = None
        self.target_y = None
        self.target_w = None
        self.target_h = None

    def toggle_language(self):
        """Dili değiştir"""
        self.lang = "en" if self.lang == "tr" else "tr"
        L = LANGUAGES[self.lang]
        
        # Tüm widget metinlerini güncelle
        self.root.title(L["title"])
        self.title_label.config(text=L["title"])
        self.btn_select.config(text=L["select_image"])
        self.btn_target.config(text=L["select_area"])
        self.btn_lang.config(text=L["lang_btn"])
        self.lbl_speed.config(text=L["speed"])
        self.lbl_size.config(text=L["size"])
        self.lbl_colors.config(text=L["colors"])
        self.lbl_color_list.config(text=L["color_list"])
        self.btn_analyze.config(text=L["analyze"])
        self.btn_draw_color.config(text=L["draw_color"])
        self.btn_stop.config(text=L["stop"])
        self.status_label.config(text=L["status_default"])

    def start_selection(self):
        self.selection_mode = "image"
        self.open_selection_window()
    
    def select_target_area(self):
        self.selection_mode = "target"
        self.open_selection_window()
    
    def open_selection_window(self):
        # Ana pencereyi gizle
        self.root.withdraw()
        time.sleep(0.3)
        
        # Tüm ekranın ekran görüntüsünü al
        self.screen_img = pyautogui.screenshot()
        self.tk_screen_img = ImageTk.PhotoImage(self.screen_img)
        
        # Ekranı kaplayan şeffafımsı bir seçim penceresi aç
        self.snipping_window = tk.Toplevel()
        self.snipping_window.attributes("-fullscreen", True)
        self.snipping_window.attributes("-alpha", 0.3)
        
        self.snip_canvas = tk.Canvas(self.snipping_window, cursor="cross", bg="grey")
        self.snip_canvas.pack(fill="both", expand=True)
        
        self.snip_canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.snip_canvas.bind("<B1-Motion>", self.on_move_press)
        self.snip_canvas.bind("<ButtonRelease-1>", self.on_button_release)
        self.snipping_window.bind("<Escape>", lambda e: self.cancel_selection())

    def on_button_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        color = 'red' if self.selection_mode == "image" else 'green'
        self.rect = self.snip_canvas.create_rectangle(self.start_x, self.start_y, 1, 1, outline=color, width=2)

    def on_move_press(self, event):
        cur_x, cur_y = (event.x, event.y)
        self.snip_canvas.coords(self.rect, self.start_x, self.start_y, cur_x, cur_y)

    def cancel_selection(self):
        self.snipping_window.destroy()
        self.root.deiconify()

    def on_button_release(self, event):
        self.end_x = event.x
        self.end_y = event.y
        
        x1 = min(self.start_x, self.end_x)
        y1 = min(self.start_y, self.end_y)
        x2 = max(self.start_x, self.end_x)
        y2 = max(self.start_y, self.end_y)
        
        if x2 - x1 > 5 and y2 - y1 > 5:
            if self.selection_mode == "image":
                # Resim seçimi
                self.cropped_image = self.screen_img.crop((x1, y1, x2, y2))
                max_size = self.size_scale.get()
                self.cropped_image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                self.btn_target.config(state=tk.NORMAL)
                self.btn_analyze.config(state=tk.NORMAL)
                self.update_preview()
                self.status_label.config(text=LANGUAGES[self.lang]["image_selected"].format(self.cropped_image.size[0], self.cropped_image.size[1]))
            else:
                # Hedef alan seçimi
                self.target_x = x1
                self.target_y = y1
                self.target_w = x2 - x1
                self.target_h = y2 - y1
                self.status_label.config(text=LANGUAGES[self.lang]["target_selected"].format(self.target_w, self.target_h))
                
        self.snipping_window.destroy()
        self.root.deiconify()
    
    def update_preview(self):
        if self.cropped_image:
            # Önizleme için küçült
            preview = self.cropped_image.copy()
            preview.thumbnail((150, 150), Image.Resampling.LANCZOS)
            self.preview_photo = ImageTk.PhotoImage(preview)
            self.preview_canvas.delete("all")
            self.preview_canvas.create_image(75, 75, image=self.preview_photo)
    
    def analyze_colors(self):
        if self.cropped_image is None:
            return
        
        # Renk sayısını al
        n_colors = self.color_scale.get()
        
        # Resmi numpy array'e çevir
        img_array = np.array(self.cropped_image)
        
        # Renk kuantizasyonu (K-Means)
        pixels = img_array.reshape(-1, 3).astype(np.float32)
        
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)
        _, labels, centers = cv2.kmeans(pixels, n_colors, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
        
        centers = centers.astype(np.uint8)
        
        # Kuantize edilmiş resmi oluştur
        quantized_pixels = centers[labels.flatten()]
        self.quantized_image = quantized_pixels.reshape(img_array.shape)
        
        # Renkleri ve sayılarını bul
        color_counts = Counter(map(tuple, quantized_pixels))
        self.colors = sorted(color_counts.items(), key=lambda x: -x[1])  # En çok olan önce
        
        # Listbox'ı güncelle
        self.color_listbox.delete(0, tk.END)
        self.drawn_colors.clear()
        
        for i, (color, count) in enumerate(self.colors):
            r, g, b = color
            percent = count / len(quantized_pixels) * 100
            self.color_listbox.insert(tk.END, f"#{i+1} RGB({r},{g},{b}) %{percent:.1f}")
        
        # Önizlemeyi güncelle
        quantized_pil = Image.fromarray(self.quantized_image)
        preview = quantized_pil.copy()
        preview.thumbnail((150, 150), Image.Resampling.LANCZOS)
        self.preview_photo = ImageTk.PhotoImage(preview)
        self.preview_canvas.delete("all")
        self.preview_canvas.create_image(75, 75, image=self.preview_photo)
        
        self.btn_draw_color.config(state=tk.NORMAL)
        self.status_label.config(text=LANGUAGES[self.lang]["colors_found"].format(len(self.colors)))
        
        # İlk rengi seç
        if self.colors:
            self.color_listbox.selection_set(0)
            self.on_color_select(None)
    
    def on_color_select(self, event):
        selection = self.color_listbox.curselection()
        if selection:
            idx = selection[0]
            color = self.colors[idx][0]
            hex_color = f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}"
            self.color_preview.delete("all")
            self.color_preview.create_rectangle(0, 0, 180, 30, fill=hex_color, outline="black")
            brightness = int(color[0]) + int(color[1]) + int(color[2])
            self.color_preview.create_text(90, 15, text=f"RGB({color[0]},{color[1]},{color[2]})", fill="white" if brightness < 380 else "black")
    
    def on_color_double_click(self, event):
        self.on_color_select(event)
        self.draw_selected_color()
    
    def on_key_press(self, key):
        if key == keyboard.Key.esc:
            if self.drawing:
                self.drawing = False
                self.root.after(0, lambda: self.status_label.config(text=LANGUAGES[self.lang]["stopped_esc"]))
    
    def stop_drawing(self):
        self.drawing = False
        self.status_label.config(text=LANGUAGES[self.lang]["stopped"])
    
    def draw_selected_color(self):
        if self.quantized_image is None or self.target_x is None:
            messagebox.showwarning(LANGUAGES[self.lang]["warning"], LANGUAGES[self.lang]["select_first"])
            return
        
        selection = self.color_listbox.curselection()
        if not selection:
            messagebox.showwarning(LANGUAGES[self.lang]["warning"], LANGUAGES[self.lang]["select_color"])
            return
        
        self.drawing = True
        self.btn_stop.config(state=tk.NORMAL)
        threading.Thread(target=self.draw_color_process, args=(selection[0],), daemon=True).start()
    
    def draw_color_process(self, color_idx):
        color = self.colors[color_idx][0]
        
        # 3 saniye bekle
        for i in range(3, 0, -1):
            if not self.drawing:
                return
            self.root.after(0, lambda t=i, c=color: self.status_label.config(
                text=LANGUAGES[self.lang]["starting_in"].format(c[0], c[1], c[2], t)))
            time.sleep(1)
        
        img_h, img_w = self.quantized_image.shape[:2]
        
        # Ölçekleme
        scale_x = self.target_w / img_w
        scale_y = self.target_h / img_h
        
        delay = self.speed_scale.get() / 1000.0
        
        # Bu renkteki pikselleri bul
        mask = np.all(self.quantized_image == color, axis=2)
        
        total_pixels = np.sum(mask)
        drawn_pixels = 0
        
        self.root.after(0, lambda: self.status_label.config(text=LANGUAGES[self.lang]["drawing"].format(0, total_pixels)))
        
        # Her piksel için hedef ekrandaki tam alanı hesapla ve doldur
        for y in range(img_h):
            if not self.drawing:
                break
            
            # Bu satırın ekrandaki y aralığı
            screen_y_start = int(self.target_y + y * scale_y)
            screen_y_end = int(self.target_y + (y + 1) * scale_y)
            
            x = 0
            while x < img_w:
                if not self.drawing:
                    break
                
                # Bu renkte bir piksel bul
                if mask[y, x]:
                    start_x = x
                    # Aynı satırda ardışık pikselleri bul
                    while x < img_w and mask[y, x]:
                        x += 1
                    end_x = x - 1
                    
                    # Ekrandaki x aralığı
                    screen_x_start = int(self.target_x + start_x * scale_x)
                    screen_x_end = int(self.target_x + (end_x + 1) * scale_x)
                    
                    # Tüm y satırlarını doldur (boşluk kalmaması için)
                    for screen_y in range(screen_y_start, max(screen_y_end, screen_y_start + 1)):
                        if not self.drawing:
                            break
                        pyautogui.moveTo(screen_x_start, screen_y, duration=delay)
                        pyautogui.mouseDown()
                        pyautogui.moveTo(screen_x_end, screen_y, duration=delay)
                        pyautogui.mouseUp()
                    
                    drawn_pixels += (end_x - start_x + 1)
                    
                    if delay > 0:
                        time.sleep(delay)
                else:
                    x += 1
            
            # Her 3 satırda bir güncelle
            if y % 3 == 0:
                self.root.after(0, lambda d=drawn_pixels, t=total_pixels: 
                    self.status_label.config(text=LANGUAGES[self.lang]["drawing"].format(d, t)))
        
        self.drawing = False
        self.drawn_colors.add(color_idx)
        
        # Çizilen rengi işaretle
        self.root.after(0, lambda: self.mark_drawn_color(color_idx))
        self.root.after(0, lambda: self.btn_stop.config(state=tk.DISABLED))
        self.root.after(0, lambda: self.status_label.config(text=LANGUAGES[self.lang]["color_done"].format(color_idx+1)))
        
        # Sonraki renge geç
        next_idx = color_idx + 1
        if next_idx < len(self.colors):
            self.root.after(0, lambda: self.color_listbox.selection_clear(0, tk.END))
            self.root.after(0, lambda: self.color_listbox.selection_set(next_idx))
            self.root.after(0, lambda: self.on_color_select(None))
    
    def mark_drawn_color(self, idx):
        text = self.color_listbox.get(idx)
        self.color_listbox.delete(idx)
        self.color_listbox.insert(idx, "✓ " + text)

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoPainter(root)
    root.mainloop()