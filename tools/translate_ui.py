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
}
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
   v=s
   for en,zh in sorted(T.items(),key=lambda x:len(x[0]),reverse=True): v=v.replace(en,zh)
   return '"'+v+'"' if v!=s else m.group(0)
  new=literal.sub(convert,old)
  if new!=old: f.write_text(new,encoding="utf-8"); changed.append(str(f.relative_to(Path(sys.argv[1]))))
print("Translated files:",len(changed))
for f in changed: print(f)
if not changed: raise SystemExit("No UI strings changed; build aborted.")
