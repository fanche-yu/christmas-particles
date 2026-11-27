import base64
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / 'template.html').read_text(encoding='utf-8')
audio = base64.b64encode((root / 'background-music.mp3').read_bytes()).decode('ascii')
qr = base64.b64encode((root / 'wechat-qr.png').read_bytes()).decode('ascii')
audio_element = (
    '<audio id="backgroundMusic" src="data:audio/mpeg;base64,' + audio
    + '" autoplay loop playsinline preload="auto" hidden aria-hidden="true"></audio>'
)
html = template.replace('__AUDIO_ELEMENT__', audio_element).replace(
    '__QR_IMAGE__', 'data:image/png;base64,' + qr
)
(root / 'index.html').write_text(html, encoding='utf-8')
print('Built self-contained index.html')
