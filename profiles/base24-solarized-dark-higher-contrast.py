#!/usr/bin/python3
# Solarized Dark Higher Contrast for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.00000000 0.15294118 0.19215686",
    "ANSIRedColor": "0.81568627 0.10588235 0.14117647",
    "ANSIGreenColor": "0.41960784 0.74509804 0.42352941",
    "ANSIYellowColor": "0.09019608 0.55294118 0.78039216",
    "ANSIBlueColor": "0.12549020 0.45882353 0.78039216",
    "ANSIMagentaColor": "0.77647059 0.10588235 0.43137255",
    "ANSICyanColor": "0.14509804 0.56862745 0.52156863",
    "ANSIWhiteColor": "0.91372549 0.88627451 0.79607843",
    "ANSIBrightBlackColor": "0.22745098 0.50980392 0.59607843",
    "ANSIBrightRedColor": "0.95686275 0.08235294 0.23137255",
    "ANSIBrightGreenColor": "0.31372549 0.93333333 0.51764706",
    "ANSIBrightYellowColor": "0.69411765 0.49411765 0.15686275",
    "ANSIBrightBlueColor": "0.09019608 0.55294118 0.78039216",
    "ANSIBrightMagentaColor": "0.88235294 0.30196078 0.55686275",
    "ANSIBrightCyanColor": "0.00000000 0.69803922 0.61960784",
    "ANSIBrightWhiteColor": "0.98823529 0.95686275 0.86274510",
    "BackgroundColor": "0.00000000 0.11764706 0.14901961",
    "TextColor": "0.68235294 0.76078431 0.72941176",
    "TextBoldColor": "0.68235294 0.76078431 0.72941176",
    "CursorColor": "0.68235294 0.76078431 0.72941176",
    "SelectionColor": "0.00000000 0.38823529 0.53333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Solarized Dark Higher Contrast"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Solarized Dark Higher Contrast.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
