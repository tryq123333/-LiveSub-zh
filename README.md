# LiveSub 简体中文汉化版

本仓库通过 GitHub Actions 从官方 LiveSub 源码固定版本构建汉化 APK。

- 上游项目：R-Dilipkumar/LiveSub-Offline-Translator
- 上游版本：v1.3.1，commit 0dc92cf65ef32591f7bd608cf2162961b477ad06
- 保留手机内部音频采集、语音识别、翻译、模型管理及悬浮字幕功能。
- 推送代码会触发构建；也可在 Actions 中手动运行。
- 只有 APK 构建成功且 jarsigner 验证通过后才会发布 Release。

说明：CI 使用临时 Android debug keystore，APK 会带有效签名。不同构建使用不同临时密钥，后续升级可能需要先卸载旧版。无需关闭 Android 的签名校验。
