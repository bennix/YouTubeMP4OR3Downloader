# YouTube MP4/MP3 Downloader (macOS)

[English](#english) | [中文说明](#chinese)

---

<a name="english"></a>
## English

A modern, high-performance GUI application for macOS to download YouTube videos as MP4 or extract audio as MP3. Built with Python, `customtkinter`, and `yt-dlp`.

### 🚀 Key Features
- **Smart Format Fetching**: Dynamically retrieves all available video resolutions (1080p, 720p, etc.) and audio qualities.
- **Bypass Bot Detection**: Integrated with browser cookie sharing (Chrome, Safari, Brave, etc.) and mobile client emulation to bypass YouTube's 429 errors and bot challenges.
- **Standalone App**: No Python environment is required for the user.
- **Audio Extraction**: High-quality MP3 conversion (192kbps).
- **Video Retention**: Option to keep the original video file along with the MP3.

### 📥 Installation & Usage

1. **Download**: Get the latest `YouTubeMP3_Signed.dmg` from the [Releases](https://github.com/bennix/YouTubeMP4OR3Downloader/releases) page.
2. **Install**:
   - Double-click the `.dmg` file.
   - Run the `一键安装并修复.command` (One-click Install & Fix) script. This will automatically copy the app to your `Applications` folder and fix the macOS Gatekeeper "Damaged App" error.
   - Alternatively, drag `YoutubeMP3.app` to `/Applications`.
3. **Launch**: Open it from your Applications folder or Launchpad.

### ⚠️ Troubleshooting (Gatekeeper)
Because this app is self-signed, macOS may show a "Damaged" or "Unidentified Developer" warning.
- **Fix**: Run the included `.command` script inside the DMG.
- **Manual Fix**: Open Terminal and run:
  `sudo xattr -rd com.apple.quarantine /Applications/YoutubeMP3.app`

---

<a name="chinese"></a>
## 中文说明

一款现代化的 macOS 桌面应用，用于下载 YouTube 视频（MP4）或提取音频（MP3）。基于 Python、`customtkinter` 和 `yt-dlp` 构建。

### 🚀 核心功能
- **动态格式抓取**：自动获取视频的所有可用分辨率（1080p、720p 等）供用户选择。
- **突破机器人检测**：支持借用主流浏览器（Chrome, Safari, Brave 等）的 Cookies，并内置移动端伪装逻辑，有效解决 YouTube 429 报错。
- **独立运行**：用户无需安装 Python 环境，双击即用。
- **高音质提取**：支持 192kbps 高质量 MP3 转换。
- **视频保留**：支持在转换 MP3 的同时保留原始视频文件。

### 📥 安装与使用

1. **下载**：从 [Releases](https://github.com/bennix/YouTubeMP4OR3Downloader/releases) 页面下载最新的 `YouTubeMP3_Signed.dmg`。
2. **安装步骤**：
   - 双击打开 `.dmg` 镜像。
   - 双击运行 **`一键安装并修复.command`** 脚本。该脚本会自动将程序复制到你的“应用程序”文件夹，并修复 macOS 因为应用未公证而提示“已损坏”的问题。
   - 或者手动将 `YoutubeMP3.app` 拖入 `/Applications` 文件夹。
3. **启动**：从“应用程序”或“启动台（Launchpad）”中点击打开。

### ⚠️ 疑难解答 (Gatekeeper 权限)
由于应用是个人签名，macOS 可能会提示“应用已损坏”或“无法验证开发者”。
- **修复方案**：运行 DMG 镜像内附带的 `.command` 修复脚本。
- **手动修复**：打开终端输入以下代码：
  `sudo xattr -rd com.apple.quarantine /Applications/YoutubeMP3.app`

## Official distribution territory and assumption of risk

**Worldwide distribution excluding the European Economic Area (EEA).** The maintainer offers this non-commercial community release outside the EEA. The maintainer distributes this release free of charge, does not display advertisements in it, and does not collect or monetize users’ personal data in connection with its distribution. The EEA comprises the Member States of the European Union, Iceland, Liechtenstein and Norway. The maintainer does not offer official installers, system images, pre-built binaries, binary updates or support to persons located in the EEA. If you are located in the EEA, please do not download these materials from the maintainer’s official distribution channels.

**Source code and future releases.** The license accompanying each version governs that version. For any future version expressly released under separate terms excluding the EEA, persons located in the EEA must not download, clone or compile the covered source code to the extent provided by those terms and permitted by applicable law. This notice preserves rights already granted, including rights under applicable open-source and third-party licenses.

**Disclaimer and user responsibility.** To the fullest extent permitted by applicable law, the software and associated materials are provided “as is,” without warranty of any kind. Users assume the risks of their own acquisition, compilation, installation and use, and are responsible for complying with laws applicable to their conduct. Back up important data, isolate experimental workflows and verify automated output. To the fullest extent permitted by law, the maintainer disclaims liability for loss of data, damage to systems or other loss arising from such use. Mandatory statutory rights and liability that cannot lawfully be excluded remain unaffected.
