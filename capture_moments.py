import os
import sys
import time
import cv2
import numpy as np
import pyautogui
import keyboard  # 引入键盘监听库
from PIL import Image

# ===================================================
# 🪟 全弹窗式交互配置
# ===================================================
# 1. 弹出输入框获取页数
user_input = pyautogui.prompt(
    text="请输入你想制作的朋友圈条数（页数）：", 
    title="朋友圈自动化录入配置", 
    default="10"
)

if user_input is None:
    print("🛑 用户取消了输入，程序安全退出。")
    sys.exit()

try:
    MAX_PAGES = int(user_input.strip())
    if MAX_PAGES <= 0:
        raise ValueError
except ValueError:
    pyautogui.alert(text="输入格式不正确，已自动将默认值设为 10 条。", title="提示")
    MAX_PAGES = 10

# 2. 弹出确认和准备提示框
pyautogui.alert(
    text=f"📌 已确认目标截取页数: {MAX_PAGES} 条。\n\n"
         "🚨 【重要提示】 🚨\n"
         "点击下面的“确定”按钮后，请在 10 秒钟内赶紧把微信【我的相册/朋友圈】窗口切换到屏幕最前台！\n\n"
         "💡 提示：在程序运行的任何时候，按下键盘上的 【Esc】 键即可瞬间安全退出！\n\n"
         "准备好了请点击确定...",
    title="操作准备提示"
)
# ===================================================

# 📡 核心安全修改：强制锁定当前脚本所在的绝对路径
current_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
output_dir = os.path.join(current_dir, "my_moments_book")

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

print("=" * 60)
print(f"📁 朋友圈图片将保存至: {output_dir}")
print(f"🚀 目标截取页数 (MAX_PAGES): {MAX_PAGES} 条")
print("⚙️ 正在留出 10 秒前台切换时间...")
print("💡 提示：随时按下 【Esc】 键可强行停止。")
print("=" * 60)

# 倒计时期间也允许按 Esc 退出
for i in range(10, 0, -1):
    if keyboard.is_pressed('esc'):
        pyautogui.alert(text="🛑 脚本已被您通过 Esc 键在倒计时阶段中止。", title="强行终止")
        sys.exit()
    print(f"⏳ 倒计时 {i} 秒，请确保微信朋友圈在最前台...", end="\r")
    time.sleep(1)
print("🚀 倒计时结束，自动化录入脚本正式启动！")
print("=" * 60)

page_counter = 1

# 从屏幕最左边开始截取
SCREENSHOT_LEFT = 0
SCREENSHOT_TOP = 100
SCREENSHOT_WIDTH = 835
SCREENSHOT_HEIGHT = 930

# 单条朋友圈详情页长截图参数
DETAIL_SCROLL_STEP = 420
DETAIL_MAX_SHOTS = 8
DETAIL_SCROLL_WAIT = 0.9
DETAIL_DIFF_THRESHOLD = 10.0

# 详情页左上角关闭按钮
EXIT_BUTTON_X = 28
EXIT_BUTTON_Y = 28

DEFAULT_SCROLL = 350
WHITE_THRESHOLD = 245
FEED_SCROLL_STEP = 60
FEED_SCROLL_WAIT = 0.08


def check_esc_key():
    """实时检查是否按下了 Esc 键，如果是则立即终止程序"""
    if keyboard.is_pressed('esc'):
        print("\n🛑 检测到按下 Esc 键，正在紧急停止程序...")
        pyautogui.alert(text="🛑 收到 Esc 键指令，自动化录入已安全停止。", title="强行终止")
        sys.exit()


def estimate_scroll_amount(image):
    """根据截图底部是否还有内容，估算下一次滚动距离。"""
    grayscale = image.convert("L")
    width, height = grayscale.size

    scan_rows = min(120, height)
    background_rows = 0

    for y in range(height - 1, height - scan_rows - 1, -1):
        check_esc_key()  # 检查退出
        pixels = [grayscale.getpixel((x, y)) for x in range(0, width, 8)]
        if not pixels:
            continue

        white_ratio = sum(1 for pixel in pixels if pixel >= WHITE_THRESHOLD) / len(pixels)
        if white_ratio >= 0.9:
            background_rows += 1
            continue
        break

    content_height = height - background_rows
    if content_height <= 0:
        return DEFAULT_SCROLL

    return int(max(160, min(DEFAULT_SCROLL, content_height * 0.45)))


def concatenate_directly(img1_pil, img2_pil):
    w1, h1 = img1_pil.size
    w2, h2 = img2_pil.size
    dst = Image.new("RGB", (max(w1, w2), h1 + h2))
    dst.paste(img1_pil, (0, 0))
    dst.paste(img2_pil, (0, h1))
    return dst


def stitch_two_images(img1_pil, img2_pil):
    img1 = cv2.cvtColor(np.array(img1_pil), cv2.COLOR_RGB2BGR)
    img2 = cv2.cvtColor(np.array(img2_pil), cv2.COLOR_RGB2BGR)
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    h1, w1 = gray1.shape
    h2, w2 = gray2.shape

    roi_h1 = int(h1 * 0.6)
    roi_h2 = int(h2 * 0.6)
    gray1_roi = gray1[h1 - roi_h1 :, :]
    gray2_roi = gray2[0:roi_h2, :]

    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(gray1_roi, None)
    kp2, des2 = sift.detectAndCompute(gray2_roi, None)

    if des1 is None or des2 is None or len(kp1) < 5 or len(kp2) < 5:
        return concatenate_directly(img1_pil, img2_pil)

    bf = cv2.BFMatcher()
    matches = bf.knnMatch(des1, des2, k=2)

    good_matches = []
    y_shifts = []

    for m_pair in matches:
        m, n = m_pair[0], m_pair[1]
        if m.distance < 0.7 * n.distance:
            pt1 = kp1[m.queryIdx].pt
            pt2 = kp2[m.trainIdx].pt
            actual_y1 = pt1[1] + (h1 - roi_h1)
            actual_y2 = pt2[1]

            if abs(pt1[0] - pt2[0]) < 3:
                stitch_y = actual_y1 - actual_y2
                if stitch_y > h1 * 0.05: 
                    good_matches.append(m)
                    y_shifts.append(stitch_y)

    if len(y_shifts) < 4:
        return concatenate_directly(img1_pil, img2_pil)

    best_stitch_y = int(np.median(y_shifts))
    if best_stitch_y <= 0:
        return concatenate_directly(img1_pil, img2_pil)

    final_h = max(h1, best_stitch_y + h2)
    result_img = np.zeros((final_h, w1, 3), dtype=np.uint8)
    result_img[0:h1, :] = img1
    result_img[best_stitch_y : best_stitch_y + h2, :] = img2

    return Image.fromarray(cv2.cvtColor(result_img, cv2.COLOR_BGR2RGB))


def stitch_detail_frames(frames):
    if not frames:
        return None
    canvas = frames[0]
    for next_frame in frames[1:]:
        canvas = stitch_two_images(canvas, next_frame)
    return canvas


def capture_single_moment():
    global page_counter
    check_esc_key()

    # 1. 打开单条朋友圈详情弹窗
    pyautogui.click()
    time.sleep(1.5)
    check_esc_key()

    # 2. 长截图拼接
    frames = []
    screenshot_region = (SCREENSHOT_LEFT, SCREENSHOT_TOP, SCREENSHOT_WIDTH, SCREENSHOT_HEIGHT)

    first_frame = pyautogui.screenshot(region=screenshot_region)
    frames.append(first_frame)
    previous_frame = first_frame
    
    for _ in range(DETAIL_MAX_SHOTS - 1):
        check_esc_key()
        pyautogui.moveTo(SCREENSHOT_LEFT + SCREENSHOT_WIDTH // 2, SCREENSHOT_TOP + SCREENSHOT_HEIGHT // 2)
        pyautogui.scroll(-DETAIL_SCROLL_STEP)
        
        # 将长休眠拆成小段，提高 Esc 键的响应灵敏度
        for _ in range(int(DETAIL_SCROLL_WAIT * 10)):
            time.sleep(0.1)
            check_esc_key()

        current_frame = pyautogui.screenshot(region=screenshot_region)
        
        img_pre = cv2.cvtColor(np.array(previous_frame), cv2.COLOR_RGB2GRAY)
        img_cur = cv2.cvtColor(np.array(current_frame), cv2.COLOR_RGB2GRAY)
        res = cv2.absdiff(img_pre, img_cur)
        if np.mean(res) <= DETAIL_DIFF_THRESHOLD:
            break

        frames.append(current_frame)
        previous_frame = current_frame

    print(f"🧩 正在使用 SIFT 算法无缝缝合第 {page_counter} 条朋友圈（共 {len(frames)} 个切片）...")
    full_image = stitch_detail_frames(frames)
    
    screenshot_path = os.path.join(output_dir, f"page_{page_counter:04d}.png")
    full_image.save(screenshot_path)
    print(f"📖 成功录入第 {page_counter} 页 -> {os.path.basename(screenshot_path)}")

    scroll_amount = estimate_scroll_amount(first_frame)
    page_counter += 1

    # 3. 返回主列表
    check_esc_key()
    pyautogui.click(EXIT_BUTTON_X, EXIT_BUTTON_Y)
    time.sleep(0.8)

    return scroll_amount


# ===================================================
# 🚀 自动化运行主控制流
# ===================================================
try:
    for i in range(MAX_PAGES):
        check_esc_key()
        print(f"\n正在处理第 {i + 1} 条...")

        scroll_amount = capture_single_moment()

        pyautogui.moveTo(500, 500)
        remaining_scroll = scroll_amount
        while remaining_scroll > 0:
            check_esc_key()
            step_scroll = min(FEED_SCROLL_STEP, remaining_scroll)
            pyautogui.scroll(-step_scroll)
            remaining_scroll -= step_scroll
            
            for _ in range(int(FEED_SCROLL_WAIT * 10) + 1):
                time.sleep(0.01)
                check_esc_key()
                
        # 间歇等待
        for _ in range(15):
            time.sleep(0.1)
            check_esc_key()

except KeyboardInterrupt:
    print("\n🛑 收到手动终止指令，自动化录入已安全停止。")

print("\n" + "=" * 60)
print(f"🎉 阶段一完成！共成功截取 {page_counter - 1} 张专属朋友圈。")
print(f"👉 请检查文件夹【{output_dir}】中的图片是否完整。")
print("=" * 60)