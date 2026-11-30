"""Jednorazowe poprawki wygenerowanego projektu iOS: opis mikrofonu, orientacja, ikona 1024 bez przezroczystości."""
import io
import sys
from PIL import Image

ROOT = sys.argv[1].rstrip('/\\') + '/'
ICON_SRC = sys.argv[2]

p = ROOT + 'ios/App/App/Info.plist'
s = io.open(p, encoding='utf-8', newline='').read()

if 'NSMicrophoneUsageDescription' not in s:
    add = ('\t<key>NSMicrophoneUsageDescription</key>\n'
           '\t<string>ID One słucha Cię przez mikrofon, żeby rozmawiać głosem.</string>\n'
           '\t<key>ITSAppUsesNonExemptEncryption</key>\n'
           '\t<false/>\n'
           '\t<key>CFBundleLocalizations</key>\n'
           '\t<array>\n\t\t<string>pl</string>\n\t</array>\n')
    a = '\t<key>LSRequiresIPhoneOS</key>'
    assert s.count(a) == 1
    s = s.replace(a, add + a)

old = ('\t<key>UISupportedInterfaceOrientations</key>\n\t<array>\n\t\t<string>UIInterfaceOrientationPortrait</string>\n'
       '\t\t<string>UIInterfaceOrientationLandscapeLeft</string>\n\t\t<string>UIInterfaceOrientationLandscapeRight</string>\n\t</array>')
new = '\t<key>UISupportedInterfaceOrientations</key>\n\t<array>\n\t\t<string>UIInterfaceOrientationPortrait</string>\n\t</array>'
if old in s:
    s = s.replace(old, new)
s = s.replace('<string>en</string>', '<string>pl</string>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(s)

# Apple odrzuca ikonę z kanałem alfa: spłaszczamy na tło aplikacji.
src = Image.open(ICON_SRC).convert('RGBA').resize((1024, 1024), Image.LANCZOS)
bg = Image.new('RGB', (1024, 1024), (0x12, 0x14, 0x16))
bg.paste(src, (0, 0), src)
bg.save(ROOT + 'ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png', 'PNG')
print('ok')
