# wetchat-moment-to-book
微信朋友圈截图成书工具

抱歉抱歉，是我理解错了！我把中英双语的 README.md 分开写了。
现在我把**中文版和英文版完整合并在同一个 README.md 文件里**。在 GitHub 上，大家通常会把英文放在前面，中文放在后面（或者反过来），并加上顶部导航。
你可以直接复制下面框里的**全部内容**，直接粘贴到你 GitHub 仓库的 README.md 文件中：
```markdown
# 🚀 WeChat Moments Seamless Long Screenshot Tool | 微信朋友圈无缝长截图自动化录入工具

A Python-based automation tool driven by Gemini to capture and seamlessly stitch WeChat Moments into long screenshots. Perfectly compatible with WeChat PC v4.1+ and immune to layout changes using pure Computer Vision.

基于 Gemini 联合调优的 Python 自动化工具，可自动截取并无缝拼接微信朋友圈长图。纯视觉流控，完美兼容微信 PC 版 4.1+ 升级，告别常规抓包与解密失效困扰。

---

## 🗺️ Table of Contents / 目录
- [English Version](#english)
  - [💡 Origin & Motivation](#-origin--motivation)
  - [✨ Key Features](#-key-features)
  - [📦 Installation & Dependencies](#-installation--dependencies)
  - [🚀 How to Use](#-how-to-use)
- [中文版](#中文)
  - [💡 项目由来](#-项目由来)
  - [✨ 核心亮点](#-核心亮点)
  - [📦 安装与依赖](#-安装与依赖)
  - [🚀 使用方法](#-使用方法)

---

## English

### 💡 Origin & Motivation
Have you ever thought about exporting your WeChat Moments to make a physical "Moments Album" as a souvenir? 
However, commercial services are expensive, and manually taking and stitching screenshots for hundreds of posts is an absolute nightmare. To make matters worse, after **WeChat PC upgraded to version 4.1+**, the underlying architecture and encryption changed completely, causing almost all traditional open-source backup tools (which relied on packet sniffing or local database extraction) to **fail overnight**.

After trying several hyped AI coding assistants like Workbuddy and Trae Solo which all failed to handle the edge cases, I collaborated with **Gemini** to build this tool. By using pure **GUI Automation (PyAutoGUI) + Computer Vision (OpenCV SIFT)**, we successfully built this seamless long screenshot generator that requires NO WeChat APIs and is 100% compatible with WeChat 4.1+!

### ✨ Key Features
- **WeChat 4.1+ Ready**: Powered by pure computer vision and GUI automation. No injection, no packet sniffing, and no database decryption—completely future-proof against WeChat updates.
- **Layer Matrix Overlap Algorithm**: Ditching the naive "cut-and-stitch" blending logic. This tool utilizes OpenCV's SIFT algorithm to extract high-precision feature points, calculating the exact Y-axis offset to seamlessly overlay the next frame onto the canvas. No more duplicated grids or repeating avatars.
- **Elegant Popup Dialogs**: No more hardcoding parameters. The script interactively prompts you with native UI dialogs asking for your target page count and providing clear setup instructions.
- **Asynchronous Esc Key Emergency Stop**: Solved the common pain point where GUI automation scripts go out of control. With high-frequency background event listening, hitting the **`Esc`** key at any moment will instantly brake and terminate the script safely.

### 📦 Installation & Dependencies
Tested and optimized on Python 3.11. Install the required libraries via your command prompt/terminal before running:

```bash
pip install opencv-python numpy pillow pyautogui keyboard

```
### 🚀 How to Use
 1. Ensure your OS display scaling is set to 100% (or fine-tune the SCREENSHOT_ coordinates in the script according to your monitor resolution).
 2. Open WeChat PC, go to your [Moments / Albums] window, and position it on the left side of your screen.
 3. Run the script: python capture_moments.py
 4. **Popup Interaction**:
   * Enter the number of posts (pages) you want to capture in the first dialog box and click OK.
   * Read the instructions in the second preparation dialog box and click OK.
 5. **Switch Window**: You have a 10-second countdown to switch the WeChat Moments window to the absolute foreground.
 6. **Emergency Braking**: If anything goes wrong or you wish to stop midway, simply press the **Esc** key on your keyboard.
## 中文
### 💡 项目由来
你想过把自己的朋友圈导出来，做成一本纸质的“朋友圈相册”留作纪念吗？
但是，市面上的代制作服务不仅收费昂贵，而且面对成百上千条朋友圈，手动截图拼接简直是场灾难。更让人绝望的是，随着 **微信 PC 版升级到 4.1 版本** 之后，底层架构和加密方式大改，GitHub 上以往通过抓包或提取本地数据库的开源备份方案**一夜之间全部失效**。
在尝试使用 Workbuddy、Trae Solo 等自动化 AI 工具均告失败后，我请出 **Gemini** 进行联合调优，硬是通过纯粹的 **视觉自动化 (PyAutoGUI) + 计算机视觉 (OpenCV SIFT)**，死磕出了这套完全不依赖微信底层 API、完美兼容最新微信 4.1+ 的无缝长截图神器！
### ✨ 核心亮点
 * **微信 4.1+ 完美兼容**：采用纯视觉自动化（GUI）与屏幕截图逻辑，不破解、不注入、不抓包，微信怎么升级都不怕。
 * **图层矩阵叠加算法（Overlap）**：摒弃了传统的“首尾拼接一刀切”逻辑，利用 OpenCV 的 SIFT 特征点高精度匹配，计算出相邻切片的 Y 轴偏移量，将新图层精准“盖”在原图上。完美解决九宫格图片、头像重复出现的“复读机”Bug。
 * **全弹窗式优雅交互**：无需在代码中死板地修改配置。启动后自动弹出可视化输入框和操作确认提示框，体验如同正规软件。
 * **Esc 键异步紧急制动**：针对自动化脚本容易“失控”、鼠标乱飞的痛点，引入了后台高频异步监听，在程序运行的任何时候按下键盘 **Esc** 键，脚本即可瞬间安全退出。
### 📦 安装与依赖
该脚本基于 Python 3.11 调试通过。运行前请先在终端（cmd/Terminal）中安装相关依赖：
```bash
pip install opencv-python numpy pillow pyautogui keyboard -i [https://pypi.tuna.tsinghua.edu.cn/simple](https://pypi.tuna.tsinghua.edu.cn/simple)

```
### 🚀 使用方法
 1. 确保你的电脑缩放率为 100%（或者根据实际屏幕分辨率微调代码中的 SCREENSHOT_ 坐标参数）。
 2. 在微信 PC 版中打开【朋友圈/我的相册】窗口，并将其拖动到屏幕左侧。
 3. 运行脚本：python capture_moments.py
 4. **弹窗交互**：
   * 在弹出的第一个输入框中输入你想截取的条数（页数），点击确定。
   * 看到第二个准备提示框后，点击确定。
 5. **前台切换**：你有 10秒钟 的时间不慌不忙地把微信朋友圈窗口切换到屏幕最前台。
 6. **紧急停止**：如果遇到突发情况或者想中途停止，随时按下键盘上的 **Esc** 键即可。
## 📄 License / 许可证
This project is open-sourced under the MIT License. Feel free to use, modify, and share!
本项目基于 MIT License 开源协议，欢迎自由使用、修改和分享！