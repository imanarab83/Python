"""import cv2
import tkinter as tk
from PIL import Image, ImageTk


img = cv2.imread("gg.jpg")
if img is None:
    print("تصویر پیدا نشد")
    exit()

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

def show_image(image):
    im = Image.fromarray(image)
    imgtk = ImageTk.PhotoImage(image=im)
    lbl.config(image=imgtk)
    lbl.image = imgtk

def show_color():
    show_image(img_rgb)

def show_gray():
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    show_image(gray)
def resize_small():
    small = cv2.resize(img_rgb, (200, 200))
    show_image(small)

def resize_large():
    large = cv2.resize(img_rgb, (600, 600))
    show_image(large)

root = tk.Tk()
root.title("نمایش تصویر")

lbl = tk.Label(root)
lbl.pack()

btn_color = tk.Button(root, text="رنگی", command=show_color)
btn_color.pack(side="left")

btn_gray = tk.Button(root, text="سیاه‌وسفید", command=show_gray)
btn_gray.pack(side="left")

btn_small = tk.Button(root, text="کوچک", command=resize_small)
btn_small.pack(side="left")

btn_large = tk.Button(root, text="بزرگ", command=resize_large)
btn_large.pack(side="left")

show_image(img_rgb)
root.mainloop()"""
from kivy.uix.video import Video
from matplotlib.pyplot import title

"""
import cv2
img = cv2.imread("gg.jpg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(img,(15,15),0)
edges = cv2.Canny(gray, 100,200)
cv2.imshow("Edges",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()"""

"""import cv2
# خواندن تصویر
img = cv2.imread("m.jpg")
if img is None:
    print("تصویر پیدا نشد")
    exit()

# نمایش اولیه
mode = "color"
scale = 1.0

while True:
    if mode == "color":
        display = img.copy()
    else:
        display = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # تغییر اندازه
    h, w = display.shape[:2]
    display = cv2.resize(display, (int(w*scale), int(h*scale)))

    cv2.imshow("Window", display)

    key = cv2.waitKey(0)

    if key == ord('c'):       # رنگی
        mode = "color"
    elif key == ord('g'):     # سیاه‌وسفید
        mode = "gray"
    elif key == ord('+'):     # بزرگ‌تر
        scale *= 1.2
    elif key == ord('-'):     # کوچک‌تر
        scale /= 1.2
    elif key == 27:           # ESC برای خروج
        break

cv2.destroyAllWindows()"""




"""import cv2
import tkinter as tk
from tkinter import colorchooser

VIDEO_PATH = "movie.mp4"

cap = None
running = False
current_filter = None
current_color = None
current_frame = 0
total_frames = 0

def apply_filter(frame):
    if current_filter == "gray":
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    elif current_filter == "edge":
        return cv2.Canny(frame, 100, 200)

    elif current_filter == "color" and current_color is not None:
        overlay = frame.copy()
        overlay[:] = current_color
        return cv2.addWeighted(frame, 0.5, overlay, 0.5, 0)

    return frame

def play_video():
    global cap, running, current_frame

    if running:
        return

    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        print("ویدیو پیدا نشد")
        return

    global total_frames
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    slider.config(to=total_frames - 1)

    running = True
    cv2.namedWindow("Video", cv2.WINDOW_NORMAL)

    while running:
        cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
        ret, frame = cap.read()
        if not ret:
            break

        frame = apply_filter(frame)
        cv2.imshow("Video", frame)

        current_frame += 1
        slider.set(current_frame)

        if cv2.waitKey(30) == 27:
            stop_video()

    stop_video()

def stop_video():
    global running, cap
    running = False
    if cap:
        cap.release()
        cap = None
    cv2.destroyAllWindows()

def next_frame():
    global current_frame
    current_frame += 1
    show_single_frame()

def prev_frame():
    global current_frame
    current_frame = max(0, current_frame - 1)
    show_single_frame()

def show_single_frame():
    global cap
    if cap is None:
        cap = cv2.VideoCapture(VIDEO_PATH)

    cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
    ret, frame = cap.read()
    if ret:
        frame = apply_filter(frame)
        cv2.imshow("Video", frame)
        slider.set(current_frame)

def slider_move(val):
    global current_frame
    current_frame = int(val)
    show_single_frame()

def set_gray():
    global current_filter
    current_filter = "gray"
    show_single_frame()

def set_edge():
    global current_filter
    current_filter = "edge"
    show_single_frame()

def set_color():
    global current_filter, current_color
    c = colorchooser.askcolor()[0]
    if c:
        r, g, b = map(int, c)
        current_color = (b, g, r)
        current_filter = "color"
        show_single_frame()

# ---------- GUI ----------
root = tk.Tk()
root.title("Frame Control Video Player")
root.geometry("400x300")

tk.Button(root, text="▶ Play", command=play_video).pack(pady=3)
tk.Button(root, text="⏹ Stop", command=stop_video).pack(pady=3)

tk.Button(root, text="⏮ Previous Frame", command=prev_frame).pack(pady=3)
tk.Button(root, text="⏭ Next Frame", command=next_frame).pack(pady=3)

slider = tk.Scale(root, from_=0, to=0, orient="horizontal",
                  label="Frame", command=slider_move)
slider.pack(fill="x", padx=10)

tk.Button(root, text="Grayscale", command=set_gray).pack(pady=3)
tk.Button(root, text="Edge", command=set_edge).pack(pady=3)
tk.Button(root, text="Color Filter", command=set_color).pack(pady=3)

root.mainloop()"""



"""
import cv2
import tkinter as tk
from tkinter import colorchooser

VIDEO_PATH = "movie.mp4"

cap = cv2.VideoCapture(VIDEO_PATH)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

current_frame = 0
playing = False
current_filter = None
current_color = None

cv2.namedWindow("Video", cv2.WINDOW_NORMAL)

def apply_filter(frame):
    if current_filter == "gray":
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    elif current_filter == "edge":
        return cv2.Canny(frame, 100, 200)
    elif current_filter == "color" and current_color:
        overlay = frame.copy()
        overlay[:] = current_color
        return cv2.addWeighted(frame, 0.5, overlay, 0.5, 0)
    return frame

def update_frame():
    global current_frame
    if playing:
        cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
        ret, frame = cap.read()
        if ret:
            frame = apply_filter(frame)
            cv2.imshow("Video", frame)
            current_frame += 1
            slider.set(current_frame)
    root.after(30, update_frame)

def play():
    global playing
    playing = True

def stop():
    global playing
    playing = False

def next_frame():
    global current_frame
    current_frame = min(total_frames - 1, current_frame + 1)
    show_single_frame()

def prev_frame():
    global current_frame
    current_frame = max(0, current_frame - 1)
    show_single_frame()

def show_single_frame():
    cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
    ret, frame = cap.read()
    if ret:
        frame = apply_filter(frame)
        cv2.imshow("Video", frame)
        slider.set(current_frame)

def slider_move(val):
    global current_frame
    current_frame = int(val)
    show_single_frame()

def set_gray():
    global current_filter
    current_filter = "gray"
    show_single_frame()

def set_edge():
    global current_filter
    current_filter = "edge"
    show_single_frame()

def set_color():
    global current_filter, current_color
    c = colorchooser.askcolor()[0]
    if c:
        r, g, b = map(int, c)
        current_color = (b, g, r)
        current_filter = "color"
        show_single_frame()

# ---------- GUI ----------
root = tk.Tk()
root.title("Smooth Video Player")
root.geometry("420x330")

tk.Button(root, text=" Play", command=play).pack()
tk.Button(root, text=" Stop", command=stop).pack()


slider = tk.Scale(root, from_=0, to=total_frames - 1,
                  orient="horizontal", command=slider_move)
slider.pack(fill="x")

tk.Button(root, text="Grayscale", command=set_gray).pack()
tk.Button(root, text="Edge", command=set_edge).pack()
tk.Button(root, text="Color", command=set_color).pack()

update_frame()
root.mainloop()

cap.release()
cv2.destroyAllWindows()"""





"""import cv2
import tkinter as tk
VIDEO_PATH = "movie.mp4"
cap = cv2.VideoCapture(VIDEO_PATH)
current_filter = "gray"
playing = False
current_frame = 0
cv2.namedWindow("Video", cv2.WINDOW_NORMAL)
def apply_filter(frame):
    if current_filter == "gray":
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    elif current_filter == "edge":
        return cv2.Canny(frame, 100, 200)
    return frame
def update_frame():
    global current_frame
    if playing:
        cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
        ret, frame = cap.read()
        if ret:
            frame = apply_filter(frame)
            cv2.imshow("Video", frame)
            current_frame += 1
        else:
            stop()
    root.after(30, update_frame)
def play():
    global playing
    playing = True
def stop():
    global playing
    playing = False
def set_gray():
    global current_filter
    current_filter = "gray"
def set_edge():
    global current_filter
    current_filter = "edge"
#GUI
root = tk.Tk()
root.title("Simple Video Filter")
root.geometry("250x180")
tk.Button(root, text=" Play", command=play).pack(pady=5)
tk.Button(root, text=" Stop", command=stop).pack(pady=5)
tk.Button(root, text="Grayscale", command=set_gray).pack(pady=5)
tk.Button(root, text="Edge Detection", command=set_edge).pack(pady=5)
update_frame()
root.mainloop()
cap.release()
cv2.destroyAllWindows()"""





"""
import cv2
cap = cv2.VideoCapture("movie.mp4")
cv2.namedWindow("Video", cv2.WINDOW_NORMAL)
filter_mode = "rgb"
while True:
    ret, frame = cap.read()
    if not ret:
        break
    if filter_mode == "gray":
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    elif filter_mode == "edge":
        frame = cv2.Canny(frame, 100, 200)
    cv2.imshow("Video", frame)
    key = cv2.waitKey(30)
    if key == ord('g'):
        filter_mode = "gray"     # کلید g → خاکستری
    elif key == ord('e'):
        filter_mode = "edge" # کلید e → لبه
    elif key == ord('x'):
        filter_mode = "rgb"
    elif key == 27:
        break                    # ESC → خروج
cap.release()
cv2.destroyAllWindows()"""





"""import cv2
import numpy as np

img = cv2.imread("im.jpg", 0)
_, binary = cv2.threshold(img, 205, 220, cv2.THRESH_BINARY)
binary = cv2.adaptiveThreshold(img, 200, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 17, 2)
kernel = np.ones((3, 3), np.uint8)

erosion = cv2.erode(binary, kernel, iterations=1)
dilation = cv2.dilate(binary, kernel, iterations=1)
opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
closing = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
gradient = cv2.morphologyEx(binary, cv2.MORPH_GRADIENT, kernel)

cv2.imshow("Original", binary)
""cv2.imshow("Erosion", erosion)
v2.imshow("Dilation", dilation)
cv2.imshow("Opening", opening)
cv2.imshow("Closing", closing)""
cv2.imshow("Gradient", gradient)

cv2.waitKey(0)
cv2.destroyAllWindows()"""








"""import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2

root = tk.Tk()
root.title("عکس وسط و دکمه‌ها اطراف")
root.geometry("900x600")


left = tk.Frame(root, width=150, bg="lightgray")
left.pack(side="left", fill="y")

right = tk.Frame(root, width=150, bg="lightgray")
right.pack(side="right", fill="y")

center = tk.Frame(root, bg="white")
center.pack(side="left", fill="both", expand=True)

label = tk.Label(center)
label.pack(expand=True)

current_img = None

def select_image():
    global current_img
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png *.jpeg *.mp4")])
    if file_path:
        current_img = cv2.imread(file_path)
        show_image(current_img)

def show_image(img):
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img)
    img_pil = img_pil.resize((500, 400))
    img_tk = ImageTk.PhotoImage(img_pil)
    label.config(image=img_tk)
    label.image = img_tk


def apply_original():
    if current_img is not None:
        show_image(current_img)

def apply_bw():
    if current_img is not None:
        gray = cv2.cvtColor(current_img, cv2.COLOR_BGR2GRAY)
        show_image(cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR))

def apply_edges():
    if current_img is not None:
        edges = cv2.Canny(current_img, 100, 200)
        show_image(cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR))

def apply_gradient():
    if current_img is not None:
        grad_x = cv2.Sobel(current_img, cv2.CV_64F, 1, 0, ksize=3)
        grad_y = cv2.Sobel(current_img, cv2.CV_64F, 0, 1, ksize=3)
        grad = cv2.convertScaleAbs(cv2.addWeighted(grad_x, 0.5, grad_y, 0.5, 0))
        show_image(grad)
def apply_erosion():
    if current_img is not None:
        erosion_y = cv2.Sobel(current_img , cv2.CV_64F , 0,1, ksize=4)
        erosion_x = cv2.Sobel(current_img , cv2.CV_64F , 1,0, ksize=5)
        erosion = cv2.convertScaleAbs(cv2.addWeighted(erosion_x, 0.5, erosion_y, 0.6, 0))
        show_image(erosion)


btn_select = tk.Button(left, text="انتخاب عکس", command=select_image)
btn_select.pack(pady=10, fill="x")

btn_bw = tk.Button(left, text="سیاه و سفید", command=apply_bw)
btn_bw.pack(pady=10, fill="x")

btn_edges = tk.Button(left, text="لبه‌ها", command=apply_edges)
btn_edges.pack(pady=10, fill="x")


original = tk.Button(right, text="ارجینال", command=apply_original)
original.pack(pady=10, fill="x")

grad = tk.Button(right, text="گرادیان", command=apply_gradient)
grad.pack(pady=10, fill="x")

grad = tk.Button(right, text="erosion", command=apply_erosion())
grad.pack(pady=10, fill="x")

root.mainloop()"""





import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
import os

# ---------- پردازش تصویر ----------
def process_image(path):
    img = cv2.imread(path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # آستانه‌گذاری برای مورفولوژی بهتر
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    kernel = np.ones((5, 5), np.uint8)

    erosion = cv2.erode(binary, kernel, iterations=1)
    dilation = cv2.dilate(binary, kernel, iterations=1)

    opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
    closing = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

    cv2.imshow("Original", img)
    cv2.imshow("Binary", binary)
    cv2.imshow("Erosion", erosion)
    cv2.imshow("Dilation", dilation)
    cv2.imshow("Opening", opening)
    cv2.imshow("Closing", closing)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

# ---------- پردازش ویدیو ----------
def process_video(path):
    cap = cv2.VideoCapture(path)
    kernel = np.ones((5, 5), np.uint8)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

        erosion = cv2.erode(binary, kernel, iterations=1)
        dilation = cv2.dilate(binary, kernel, iterations=1)

        cv2.imshow("Original Video", frame)
        cv2.imshow("Erosion", erosion)
        cv2.imshow("Dilation", dilation)

        if cv2.waitKey(25) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# ---------- انتخاب فایل ----------
def select_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Media files", "*.jpg *.png *.jpeg *.mp4 *.avi *.mov")]
    )

    if not file_path:
        return

    ext = os.path.splitext(file_path)[1].lower()

    if ext in [".jpg", ".png", ".jpeg"]:
        process_image(file_path)
    elif ext in [".mp4", ".avi", ".mov"]:
        process_video(file_path)

# ---------- رابط گرافیکی ----------
root = tk.Tk()
root.title("Morphological Processing")

window_width = 400
window_height = 200
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

btn = tk.Button(
    root,
    text="انتخاب عکس یا ویدیو",
    font=("Tahoma", 14),
    command=select_file,
    width=20,
    height=2
)
btn.pack(expand=True)

root.mainloop()