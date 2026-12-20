#!/usr/bin/python3
# Lumina Espresso Light for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.96078431 0.91764706 0.87058824",
    "ANSIRedColor": "0.51764706 0.12941176 0.12549020",
    "ANSIGreenColor": "0.08235294 0.45490196 0.30196078",
    "ANSIYellowColor": "0.42745098 0.30588235 0.21176471",
    "ANSIBlueColor": "0.15686275 0.40784314 0.63921569",
    "ANSIMagentaColor": "0.43921569 0.28627451 0.63137255",
    "ANSICyanColor": "0.00000000 0.43921569 0.51372549",
    "ANSIWhiteColor": "0.32156863 0.27058824 0.21176471",
    "ANSIBrightBlackColor": "0.85098039 0.80784314 0.76078431",
    "ANSIBrightRedColor": "0.37254902 0.12549020 0.11764706",
    "ANSIBrightGreenColor": "0.00000000 0.36862745 0.23529412",
    "ANSIBrightYellowColor": "0.39607843 0.20392157 0.00000000",
    "ANSIBrightBlueColor": "0.10196078 0.32941176 0.53333333",
    "ANSIBrightMagentaColor": "0.43921569 0.21960784 0.41960784",
    "ANSIBrightCyanColor": "0.00000000 0.35294118 0.41568627",
    "ANSIBrightWhiteColor": "0.22352941 0.14901961 0.10588235",
    "BackgroundColor": "0.98823529 0.94117647 0.89019608",
    "TextColor": "0.22352941 0.14901961 0.10588235",
    "TextBoldColor": "0.22352941 0.14901961 0.10588235",
    "CursorColor": "0.22352941 0.14901961 0.10588235",
    "SelectionColor": "0.91372549 0.87058824 0.82352941"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Espresso Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Espresso Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
