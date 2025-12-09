from PIL import Image
import os



# 打开 GIF 文件
gif = Image.open("resources/20251208_135205026_iOS.gif")

# 逐帧保存
for frame_index in range(gif.n_frames):
    gif.seek(frame_index)
    frame = gif.copy()
    frame.save(f"resources/frame_{frame_index:03d}.png", "PNG")
    print(f"Saved frame_{frame_index:03d}.png")