#!/usr/bin/python3
# Firefox Dev for macOS Terminal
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
    "ANSIRedColor": "0.90196078 0.21960784 0.32549020",
    "ANSIGreenColor": "0.36862745 0.72156863 0.23529412",
    "ANSIYellowColor": "0.00000000 0.43529412 0.75294118",
    "ANSIBlueColor": "0.20784314 0.61568627 0.87450980",
    "ANSIMagentaColor": "0.84313725 0.36078431 1.00000000",
    "ANSICyanColor": "0.29411765 0.45098039 0.63529412",
    "ANSIWhiteColor": "0.86274510 0.86274510 0.86274510",
    "ANSIBrightBlackColor": "0.21568627 0.30196078 0.32549020",
    "ANSIBrightRedColor": "0.88235294 0.00000000 0.24705882",
    "ANSIBrightGreenColor": "0.11372549 0.56470588 0.00000000",
    "ANSIBrightYellowColor": "0.80000000 0.57647059 0.03137255",
    "ANSIBrightBlueColor": "0.00000000 0.43529412 0.75294118",
    "ANSIBrightMagentaColor": "0.63529412 0.00000000 0.85490196",
    "ANSIBrightCyanColor": "0.00000000 0.34117647 0.58039216",
    "ANSIBrightWhiteColor": "0.88627451 0.88627451 0.88627451",
    "BackgroundColor": "0.05490196 0.06274510 0.06666667",
    "TextColor": "0.64705882 0.67450980 0.68235294",
    "TextBoldColor": "0.64705882 0.67450980 0.68235294",
    "CursorColor": "0.64705882 0.67450980 0.68235294",
    "SelectionColor": "0.00000000 0.11764706 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Firefox Dev"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Firefox Dev.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
