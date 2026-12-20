#!/usr/bin/python3
# 0x96f for macOS Terminal
# License: MIT
# Scheme author: Filip Janevski (https://0x96f.dev/theme)
# Scheme system: base16
# Template author: vbwx (https://github.com/vbwx)

import plistlib, sys, os

def color_plist(color):
    plist = {
        "$archiver": "NSKeyedArchiver",
        "$objects": [
            "$null",
            {
                "$class": plistlib.UID(2),
                "NSColorSpace": 2,
                "NSRGB": color.encode("ascii") + b"\0"
            },
            {
                "$classes": ["NSColor", "NSObject"],
                "$classname": "NSColor"
            }
        ],
        "$top": {
            "root": plistlib.UID(1),
        },
        "$version": 100000
    }
    return plistlib.dumps(plist, fmt=plistlib.FMT_BINARY)

path = os.path.dirname(os.path.abspath(__file__))
template_path = os.path.normpath(path + "/../templates")
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.23137255 0.22352941 0.23529412",
    "ANSIRedColor": "1.00000000 0.44705882 0.44705882",
    "ANSIGreenColor": "0.73725490 0.87450980 0.34901961",
    "ANSIYellowColor": "1.00000000 0.79215686 0.34509804",
    "ANSIBlueColor": "0.28627451 0.79215686 0.89411765",
    "ANSIMagentaColor": "0.62745098 0.57647059 0.88627451",
    "ANSICyanColor": "0.68235294 0.90980392 0.95686275",
    "ANSIWhiteColor": "0.91764706 0.91372549 0.92156863",
    "ANSIBrightBlackColor": "0.40392157 0.39607843 0.40392157",
    "ANSIBrightRedColor": "1.00000000 0.44705882 0.44705882",
    "ANSIBrightGreenColor": "0.73725490 0.87450980 0.34901961",
    "ANSIBrightYellowColor": "1.00000000 0.79215686 0.34509804",
    "ANSIBrightBlueColor": "0.28627451 0.79215686 0.89411765",
    "ANSIBrightMagentaColor": "0.62745098 0.57647059 0.88627451",
    "ANSIBrightCyanColor": "0.68235294 0.90980392 0.95686275",
    "ANSIBrightWhiteColor": "0.98823529 0.98823529 0.98823529",
    "BackgroundColor": "0.14901961 0.14117647 0.15294118",
    "TextColor": "0.98823529 0.98823529 0.98823529",
    "TextBoldColor": "0.98823529 0.98823529 0.98823529",
    "CursorColor": "0.98823529 0.98823529 0.98823529",
    "SelectionColor": "0.31764706 0.30980392 0.32156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "0x96f"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "0x96f.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
