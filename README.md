# 苹果拳 (RingoPunch)

## 你想被椎名林檎打吗？
## 你想每天被椎名林檎打吗？？
## 你想每时每刻都被椎名林檎打吗？？？

### 这个项目或许能帮助你实现这个愿望 🍎🥊

这是一个基于 Python `tkinter` 开发的桌面宠物应用。它会在你的桌面上生成一只迷你的椎名林檎，当你点击鼠标时，她会对你“重拳出击”！

---

## ✨ 功能特性

*   **实时互动**：
    *   **待机模式**：平时她会安静地待在桌面上（播放 Idle 动画）。
    *   **攻击模式**：每当你在电脑任何位置点击**鼠标左键**，她就会立刻切换到挥拳动画，伴随你的操作一起“输出”！
*   **自由调整**：
    *   **拖拽移动**：按住左键即可随意拖动宠物位置。
    *   **滚轮缩放**：鼠标对准宠物滚动滚轮，可以放大或缩小显示尺寸。
*   **始终置顶**：即使打开其他窗口，她也会始终悬浮在最上层，时刻监督（殴打）你。
*   **透明背景**：完美融入桌面背景，没有难看的窗口边框。

## 🚀 使用方法

### 方式一：直接运行（仅限windows系统）

1.  在 `dist` 文件夹中找到 `Ringo Punch.exe`。
2.  双击运行即可。

### 方式二：源码运行

如果你想自己修改或调试代码：

1.  克隆本项目或是下载源码。
2.  确保安装了 Python 3.6+。
3.  安装依赖库：
    ```bash
    pip install pillow pynput
    ```
4.  运行程序：
    ```bash
    python desktop_pet.py
    ```

## 🎮 操作指南

| 动作 | 操作方式 |
| :--- | :--- |
| **移动位置** | 鼠标左键按住宠物并拖动 |
| **调整大小** | 鼠标光标悬停在宠物上，滚动滚轮 |
| **触发攻击** | 在屏幕任意位置点击鼠标左键 |
| **退出程序** | **同时按住鼠标左键和右键**（防止误触退出） |

## 📦 自定义资源

程序默认加载以下路径的图片序列：
*   `resources/notPunch`：待机动作
*   `resources/punch`：攻击动作

如果你有其他喜欢的动图（PNG格式），可以替换对应目录下的文件（文件名需按顺序排列），制作专属的桌面宠物！

## 🔨 打包

如果包含修改，可以使用 PyInstaller 重新打包：

```bash
pyinstaller --noconsole --onefile --icon=icon.ico --add-data "resources;resources" --name DesktopPet --clean desktop_pet.py
```

## 🙏 致谢

特别感谢 Bilibili UP 主 **[YuNInono](https://space.bilibili.com/796838?spm_id_from=333.788.upinfo.head.click)** 提供的最初灵感和 GIF 素材。

相关视频：
*   [【进来奖励被椎名林檎打十秒钟】](https://www.bilibili.com/video/BV1eH4y13793/?share_source=copy_web&vd_source=eaeac9f48ff02c849d58460dfb19b3e3)

---

*Enjoy getting punched!*

