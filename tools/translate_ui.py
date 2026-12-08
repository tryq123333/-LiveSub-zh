#!/usr/bin/env python3
from pathlib import Path
import re, sys
root=Path(sys.argv[1])/"app/src/main/java/com/example"
# Exact English UI phrases -> Simplified Chinese. Technical model/language names stay unchanged.
T={
"Live subtitles for any app":"任意应用实时字幕",
"Speech models and language packs":"语音模型与语言包",
"How subtitles look and behave":"字幕显示设置",
"Translate":"翻译","Models":"模型","Settings":"设置","History":"历史记录",
"Dismiss":"关闭","Recognition":"识别","Subtitles":"字幕","Spoken language":"语音语言",
"Subtitles in":"字幕语言","Select Source":"选择源语言","Select Target":"选择目标语言",
"Swap Languages":"交换语言","Background noise removal":"背景降噪",
"Text size":"文字大小","Lines shown":"显示行数","Scroll-back limit":"历史回看条数",
"Subtitle style":"字幕样式","Roll-up":"滚动","Movie":"影视","Live":"实时",
"Text position":"文字位置","Auto":"自动","Left":"左侧","Center":"居中","Right":"右侧",
"Developer settings":"开发者设置","Developer":"开发者","Reset":"重置",
"Restore defaults":"恢复默认值","Normal":"普通","Strong":"强","Off":"关闭",
"Get it":"获取","Download":"下载","Downloading":"正在下载","Installed":"已安装",
"Not installed":"未安装","Available":"可用","Delete":"删除","Import":"导入",
"Speech model":"语音模型","Translation pack":"翻译语言包","Language packs":"语言包",
"Manage models":"管理模型","Manage Models":"管理模型","Vosk models":"Vosk 模型",
"Choose file":"选择文件","Model in use":"当前使用的模型","No model selected":"尚未选择模型",
"Download model":"下载模型","Download translation pack":"下载翻译语言包",
"Source language":"源语言","Target language":"目标语言","Auto-Detect":"自动检测",
"History is empty":"暂无历史记录","Clear history":"清空历史记录","Clear all":"全部清除",
"Copy":"复制","Copied":"已复制","Listening":"正在聆听","Not listening":"未聆听",
"Preparing":"准备中","Loading":"正在加载","Ready":"就绪","Error":"错误","Warning":"警告",
"Allow":"允许","Cancel":"取消","OK":"确定","Save":"保存","Apply":"应用",
"Audio source":"音频来源","Phone audio":"手机内部声音","Microphone":"麦克风",
"Start":"开始","Stop":"停止","Pause":"暂停","Resume":"继续","Close":"关闭",
"Display over other apps":"显示在其他应用上层","Open settings":"打开设置",
"Permission required":"需要授予权限","Translation pack missing":"缺少翻译语言包",
"Show floating subtitles":"显示悬浮字幕","Floating subtitles":"悬浮字幕",
"Subtitle window":"字幕窗口","Opacity":"透明度","Background":"背景","Font size":"字体大小",
"Max lines":"最大行数","Scroll back":"回看","Always":"始终","Never":"从不",
"Audio":"音频","General":"常规","Appearance":"外观","Advanced":"高级",
"Noise reduction":"降噪","Voice boost":"人声增强","Filter":"滤波",
"Reset settings":"重置设置","Are you sure?":"确定要继续吗？","Back":"返回",
"Next":"下一步","Done":"完成","Clear":"清除","Show history":"查看历史记录",
"Double-tap to hide controls":"双击隐藏控制项","Double-tap to show controls":"双击显示控制项",
"Lock":"锁定","Unlock":"解除锁定","Show controls":"显示控制项","Hide controls":"隐藏控制项",
"Instant":"即时","About 1 second":"约 1 秒","Preferred latency":"识别速度偏好",
"Detected: ":"已检测到：",
" (not downloaded)":"（未下载）",
"Change":"更改",
"Subtitles fall behind and some speech is skipped. Try a faster model ":"字幕会落后并漏掉部分语音。建议更换更快的模型：",
" or the Instant latency.":"，或切换到即时识别模式。",
"Speech is heard but can't be translated. Download the pack in Models.":"已识别到语音，但无法翻译。请到“模型”页面下载对应语言包。",
"Get set up":"开始设置",
"Download a speech model for the language you'll listen to. It runs on your phone.":"下载你要收听语言对应的语音模型。所有识别都在手机本地运行。",
"Listens to people talking around you":"收听手机周围的人声",
"Listens to videos, games and other apps on this phone":"收听手机中视频、游戏及其他应用的声音",
"Translation":"翻译结果","Now":"当前","Listening…":"正在聆听…","No subtitles yet":"还没有字幕",
"Play a video or start talking. Subtitles appear here and over your other apps.":"播放视频或开始说话，字幕会显示在这里，也可以悬浮在其他应用上。",
"Press Start, then open any video or game. Tap a line later to copy it.":"点击“开始”，再打开视频或游戏。之后点击字幕行即可复制。",
"Start subtitles":"开始字幕","Hide floating subtitles":"隐藏悬浮字幕","Show floating subtitles":"显示悬浮字幕",
"Subtitles float over your other apps once you start":"开始后，字幕会悬浮显示在其他应用上层",
"Use the subtitles button to float them over other apps":"点击字幕按钮，让字幕悬浮在其他应用上层",
"Recognition mode":"识别模式","Cleans crowd, street and other background sound out of the audio before speech is recognized. ":"在语音识别前削弱人群、街道等背景噪声。",
"Strong removes the most, but can blur soft words. Default: Normal":"强降噪效果最明显，但可能模糊轻声语句。默认：普通",
"You can also drag the corner of the floating subtitles: sideways for width, up or down for lines.":"也可以拖动悬浮字幕窗口角落调整：左右改变宽度，上下改变行数。",
"Roll-up style: how many past subtitles you can scroll back to.":"滚动样式下可向上回看的字幕条数。",
"Roll-up: lines stack and roll up, scroll back to reread. Movie: whole cards that hold. Live: one line rewritten as words arrive.":"滚动：多行字幕逐条上移，可回看。影视：整句字幕卡片停留显示。实时：随语音更新当前一行。",
"Auto puts right-to-left languages such as Arabic on the right and the rest on the left.":"自动模式会将阿拉伯语等从右向左书写的语言靠右显示，其他语言靠左显示。",
"Keep subtitles on screen":"字幕停留时间","Until next":"直到下一句出现",
"Open subtitles when starting":"开始时自动打开悬浮字幕",
"Show the floating subtitles over other apps as soon as you press Start":"点击“开始”后立即在其他应用上显示悬浮字幕",
"Show original speech":"同时显示原文","Show what was said above the translation":"在译文上方显示识别出的原文",
"Reset to defaults":"恢复默认设置","Audio and recognition tuning. The defaults work for most audio.":"音频与识别高级调节。大多数情况下建议使用默认设置。",
"Changes apply the next time subtitles start.":"更改将在下次启动字幕时生效。",
"Boost quiet voices":"增强轻声人声",
"Raises soft, breathy or husky speech to a normal level (up to +18 dB). Default: on":"提高轻声、气声或沙哑人声的音量（最高 +18 dB）。默认：开启",
"Remove low rumble":"过滤低频轰鸣","Filters hum and deep bass below 80 Hz. Speech is not affected. Default: on":"过滤 80 Hz 以下的嗡鸣和低频声音，不影响人声。默认：开启",
"Background noise gate":"背景噪声门","Turns down quiet sound between sentences. Can cut soft speakers. Default: off":"降低句子间的微弱声音，但可能截掉轻声说话。默认：关闭",
"Pause that ends a sentence":"句子结束判定停顿时长",
"Restart after no words":"无识别文字后重新启动",
"A pause only ends a sentence once it is at least this long, so short fragments are not translated on their own. Default: off":"只有停顿达到此时长才判定句子结束，避免短片段单独翻译。默认：关闭",
"One-character lines":"单字符字幕处理",
"When a sentence ends after one character: join it to the start of the next sentence so the meaning stays whole, drop it as noise, or keep it as its own line. Default: join":"句子只识别出一个字符时，可将其并入下一句、作为噪声丢弃，或单独保留。默认：合并到下一句",
"Join next":"合并到下一句","Drop":"丢弃","Keep":"保留",
"Translate whole sentences":"整句翻译",
"Hold the pieces of a sentence that is split by a short pause and translate it once it is finished. Better translations, slightly later. Default: on":"短暂停顿导致句子被拆开时，先暂存片段，整句结束后再翻译。准确度更好，但稍有延迟。默认：开启",
"Filter music and noise":"过滤音乐与噪声",
"Drop recognized text that looks like music or noise: filler sounds, repeated syllables, and stray characters in another script (for example Chinese characters during English speech). Default: on":"过滤疑似音乐或噪声的识别文本，例如填充音、重复音节，以及混入其他文字体系的杂乱字符。默认：开启",
"Longest sentence":"最长句子时长","Auto-detect certainty":"自动检测置信度",
"Recover from stalls":"卡顿自动恢复",
"Restart recognition if audio flows but no new words appear for 8 s. Default: on":"如果音频持续输入但 8 秒没有新文字，则重新启动识别。默认：开启",
"Save recognizer audio":"保存识别器接收的音频",
"Records up to 2 minutes of the audio the speech engine receives, for troubleshooting. Default: off":"为排查问题，最多录制语音识别引擎实际收到的 2 分钟音频。默认：关闭",
"Subtitle rendering":"字幕渲染","Text shadow":"文字阴影",
"Keeps text readable over bright video. Default: on":"让字幕在明亮画面上仍清晰可读。默认：开启",
"Shadow softness":"阴影柔和度","Reset developer settings":"重置开发者设置",
"The app transcribes with one model at a time: the one marked In use. ":"应用一次只使用一个语音模型，即标记为“正在使用”的模型。",
"Each latency keeps its own model. Downloading a model doesn't switch to it.":"即时和约 1 秒模式分别使用各自的模型。下载模型不会自动切换。",
"Instant (live words)":"即时（实时出字）","About 1 second (whole phrases, most accurate)":"约 1 秒（整句识别，更准确）",
"Translation packs":"翻译语言包","Google ML Kit, about 30 MB each. Download the language you listen to and the one you read.":"使用 Google ML Kit，每种语言包约 30 MB。请下载语音原文语言和字幕目标语言的语言包。",
"Words appear while they are spoken. Quickest, but mishears more.":"说话时立即显示文字，速度最快，但误识别可能更多。",
"Text appears sentence by sentence, usually within a few seconds, with punctuation and far fewer mistakes.":"通常几秒内按整句显示，带有标点，识别错误更少。",
"Import a downloaded ZIP model from your device. Runs fully offline.":"从设备导入已下载的 ZIP 模型，完全离线运行。",
"No local Vosk models imported yet.":"尚未导入本地 Vosk 模型。",
"Imported locally":"已导入到本地","Use":"使用","Delete Vosk model":"删除 Vosk 模型",
"Switch back to Sherpa-ONNX models":"切换回 Sherpa-ONNX 模型","Importing ZIP…":"正在导入 ZIP…",
"Import Vosk ZIP model":"导入 Vosk ZIP 模型","Checking free space…":"正在检查可用空间…",
"Unpacking… big models can take a few minutes":"正在解压…大型模型可能需要几分钟",
"Installed · transcribing with this model":"已安装 · 当前正使用此模型识别",
"Use this model":"使用此模型","Another download is running":"另一个下载任务正在进行",
"Resize: drag sideways for width, up or down for lines":"调整大小：左右拖动改变宽度，上下拖动改变行数",
"Paused":"已暂停","Unlock position":"解除位置锁定","Lock position":"锁定位置",
"Subtitle settings":"字幕设置","Stop and close":"停止并关闭","Press Start in LiveSub":"请在 LiveSub 中点击“开始”",
"[Translation Paused]":"[翻译已暂停]","Subtitles will stream":"字幕将在此实时显示",
"Translation will appear":"译文将在此显示","Waiting":"等待中","Size":"大小","Lines":"行数",
"Style":"样式","Align":"对齐","Keep on screen":"字幕停留","Original speech":"原文",
"Tip: double-tap the subtitles to hide the controls. Drag the corner to resize.":"提示：双击字幕可隐藏控制项。拖动角落可调整窗口大小。",
"Back to live subtitles":"返回实时字幕","No saved transcripts yet":"暂无已保存的字幕记录",
"Start audio capture to record live translations":"开始采集音频即可记录实时翻译","Transcript":"字幕记录",
"Start audio capture":"开始采集音频",
"Speech recognition":"语音识别","Open subtitles when starting":"启动时打开字幕",
"Reset to defaults":"恢复默认设置","Shortest sentence":"最短句子长度",
"  ·  your latency":"  ·  当前识别模式","Preferred latency":"识别速度偏好",
"In use":"正在使用","ALL":"全部","and 15 more":"及另外 15 种",
"99 languages":"99 种语言","more":"更多","languages":"种语言",
"Theme":"主题","history":"历史记录","No saved transcripts yet":"暂无已保存的字幕记录",
"Use the subtitles button to float them over other apps":"点击字幕按钮，让字幕悬浮在其他应用上层"
};

literal=re.compile(r'"(?:\\.|[^"\\])*"')
changed=[]
for folder in ("ui","overlay"):
 p=root/folder
 if not p.exists(): continue
 for f in p.rglob("*.kt"):
  old=f.read_text(encoding="utf-8")
  def convert(m):
   s=m.group(0)[1:-1]
   if "$" in s or s.startswith(("tab_","test_","chip_","slider_")): return m.group(0)
   # Exact literal lookup avoids corrupting product/model names such as LiveSub.
   return '"'+T[s]+'"' if s in T else m.group(0)
  new=literal.sub(convert,old)
  if new!=old: f.write_text(new,encoding="utf-8"); changed.append(str(f.relative_to(Path(sys.argv[1]))))
# Translate Android launcher name and foreground notification/channel labels.
xml = Path(sys.argv[1])/"app/src/main/res/values/strings.xml"
if xml.exists():
    x = xml.read_text(encoding="utf-8")
    replacements = {
        "LiveAudio Translate":"LiveSub 简体中文",
        "Live Audio Capture Active":"正在采集手机音频",
        "Capturing and translating device internal audio":"正在采集并翻译设备内部音频",
        "Audio Capture Service":"音频采集服务",
        "Notifications for ongoing internal audio capture":"内部音频采集状态通知",
        "Audio Translation Alerts":"音频翻译提醒",
        "Alerts for translation and capture errors":"翻译与音频采集错误提醒",
        "Live Subtitles":"实时字幕",
        ">Stop<":">停止<",
    }
    for en, zh in replacements.items(): x = x.replace(en, zh)
    xml.write_text(x, encoding="utf-8")
    print("Translated Android app label and notification strings")
# Keep the upstream Robolectric app-label assertion aligned with the localized resource.
test_file = Path(sys.argv[1])/"app/src/test/java/com/example/ExampleRobolectricTest.kt"
if test_file.exists():
    test_text = test_file.read_text(encoding="utf-8")
    test_text = test_text.replace('assertEquals("LiveAudio Translate", appName)', 'assertEquals("LiveSub 简体中文", appName)')
    test_file.write_text(test_text, encoding="utf-8")
    print("Updated Robolectric app-name expectation")

print("Translated files:",len(changed))
for f in changed: print(f)
if not changed: raise SystemExit("No UI strings changed; build aborted.")
