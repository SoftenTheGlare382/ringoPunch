import os
import sys
import tkinter as tk
from PIL import Image, ImageTk
from pynput import mouse


# 在文件最顶部（import 之后）
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    full_path = os.path.join(base_path, relative_path)
    print(f"[DEBUG] 请求路径: {relative_path} → 实际路径: {full_path}")
    return full_path

class GlobalDesktopPet:
    def __init__(self, idle_dir="resources/notPunch", punch_dir="resources/punch", fps=30):
        self.fps = fps
        self.delay = int(1000 / fps)

        # 加载原始帧（PIL Image）
        self.idle_imgs = self.load_images(resource_path(idle_dir))
        self.punch_imgs = self.load_images(resource_path(punch_dir))
        if not self.idle_imgs or not self.punch_imgs:
            raise FileNotFoundError("请确保 notPunch/ 和 punch/ 目录存在且包含 PNG 图片！")

        self.orig_w, self.orig_h = self.idle_imgs[0].size

        # === 设置初始大小为 193x165 ===
        target_w, target_h = 193, 165
        self.scale = min(target_w / self.orig_w, target_h / self.orig_h)  # 保持比例
        # 如果你想强制拉伸成 193x165（不保比例），用：
        # self.scale_x = target_w / self.orig_w
        # self.scale_y = target_h / self.orig_h
        # 但这里我们保持比例更美观

        # 缩放限制
        self.min_scale = 0.1
        self.max_scale = 3.0

        # 状态
        self.global_mouse_down = False
        self.is_dragging = False
        self.frame_index = 0
        self.current_imgs = self.idle_imgs

        # 双键退出状态
        self.left_down = False
        self.right_down = False

        # 创建窗口
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.wm_attributes('-topmost', True)
        self.root.wm_attributes('-transparentcolor', 'black')

        # === 设置初始位置 (1341, 652) ===
        init_x, init_y = 1341, 652
        self.root.geometry(f"+{init_x}+{init_y}")

        self.label = tk.Label(self.root, bg='black')
        self.label.pack()

        # 绑定事件
        self.label.bind("<Enter>", self.on_enter)
        self.label.bind("<Leave>", self.on_leave)
        self.root.bind("<MouseWheel>", self.on_mouse_wheel)   # Windows
        self.root.bind("<Button-4>", self.on_mouse_wheel)     # Linux up
        self.root.bind("<Button-5>", self.on_mouse_wheel)     # Linux down

        # 鼠标按钮（用于拖动 + 双键退出）
        self.label.bind("<Button-1>", self.on_left_click)
        self.label.bind("<Button-3>", self.on_right_click)
        self.label.bind("<ButtonRelease-1>", self.on_left_release)
        self.label.bind("<ButtonRelease-3>", self.on_right_release)
        self.label.bind("<B1-Motion>", self.on_drag)

        # 全局鼠标监听（punch）
        self.mouse_listener = mouse.Listener(on_click=self.on_global_click)
        self.mouse_listener.start()

        try:
            icon_img = ImageTk.PhotoImage(file=resource_path("resources/punch/frame_000.png"))  # 替换为你自己的图标文件名
            self.root.iconphoto(True, icon_img)
        except Exception as e:
            print(f"警告：无法加载图标 icon.png - {e}")

        self.animate()

    def load_images(self, folder):
        imgs = []
        try:
            files = sorted(f for f in os.listdir(folder) if f.lower().endswith('.png'))
            for f in files:
                img = Image.open(os.path.join(folder, f)).convert("RGBA")
                imgs.append(img)
        except Exception as e:
            print(f"加载 {folder} 失败: {e}")
        return imgs

    # === 悬停检测 ===
    def on_enter(self, event):
        self._mouse_in = True

    def on_leave(self, event):
        self._mouse_in = False

    # === 滚轮缩放 ===
    def on_mouse_wheel(self, event):
        if not getattr(self, '_mouse_in', False):
            return
        factor = 1.05 if (event.num == 4 or event.delta > 0) else 0.95
        new_scale = self.scale * factor
        new_scale = max(self.min_scale, min(self.max_scale, new_scale))
        self.scale = new_scale

    # === 全局 punch ===
    def on_global_click(self, x, y, button, pressed):
        if button == mouse.Button.left:
            self.root.after(0, self.set_punch_state, pressed)

    def set_punch_state(self, is_down):
        self.global_mouse_down = is_down
        if not self.is_dragging:
            self.current_imgs = self.punch_imgs if is_down else self.idle_imgs
            self.frame_index = 0

    # === 鼠标按钮（拖动 + 退出）===
    def on_left_click(self, event):
        self.left_down = True
        if self.left_down and self.right_down:
            self.quit_app()
        else:
            self.is_dragging = True

    def on_right_click(self, event):
        self.right_down = True
        if self.left_down and self.right_down:
            self.quit_app()

    def on_left_release(self, event):
        self.left_down = False
        if self.is_dragging:
            self.is_dragging = False
            self.set_punch_state(self.global_mouse_down)

    def on_right_release(self, event):
        self.right_down = False

    # === 拖动（中心锚点）===
    def on_drag(self, event):
        if self.is_dragging:
            w = int(self.orig_w * self.scale)
            h = int(self.orig_h * self.scale)
            x = self.root.winfo_pointerx() - w // 2
            y = self.root.winfo_pointery() - h // 2
            self.root.geometry(f"+{x}+{y}")

    # === 丝滑动画 ===
    def animate(self):
        if not self.is_dragging:
            w = max(1, int(self.orig_w * self.scale))
            h = max(1, int(self.orig_h * self.scale))
            img = self.current_imgs[self.frame_index]
            resized = img.resize((w, h), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(resized)
            self.label.config(image=photo)
            self.label.image = photo  # 防止被垃圾回收
            self.frame_index = (self.frame_index + 1) % len(self.current_imgs)
        self.root.after(self.delay, self.animate)

    # === 退出 ===
    def quit_app(self):
        print("检测到左键+右键，正在退出...")
        self.mouse_listener.stop()
        self.root.quit()
        self.root.destroy()

    def run(self):
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.quit_app()


if __name__ == "__main__":

    pet = GlobalDesktopPet(fps=30)
    pet.run()