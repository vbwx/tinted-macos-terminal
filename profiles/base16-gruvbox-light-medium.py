#!/usr/bin/python3
# Gruvbox light, medium for macOS Terminal
# License: MIT
# Scheme author: Dawid Kurek (dawikur@gmail.com), morhetz (https://github.com/morhetz/gruvbox)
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
    "ANSIBlackColor": "0.92156863 0.85882353 0.69803922",
    "ANSIRedColor": "0.61568627 0.00000000 0.02352941",
    "ANSIGreenColor": "0.47450980 0.45490196 0.05490196",
    "ANSIYellowColor": "0.70980392 0.46274510 0.07843137",
    "ANSIBlueColor": "0.02745098 0.40000000 0.47058824",
    "ANSIMagentaColor": "0.56078431 0.24705882 0.44313725",
    "ANSICyanColor": "0.25882353 0.48235294 0.34509804",
    "ANSIWhiteColor": "0.23529412 0.21960784 0.21176471",
    "ANSIBrightBlackColor": "0.74117647 0.68235294 0.57647059",
    "ANSIBrightRedColor": "0.61568627 0.00000000 0.02352941",
    "ANSIBrightGreenColor": "0.47450980 0.45490196 0.05490196",
    "ANSIBrightYellowColor": "0.70980392 0.46274510 0.07843137",
    "ANSIBrightBlueColor": "0.02745098 0.40000000 0.47058824",
    "ANSIBrightMagentaColor": "0.56078431 0.24705882 0.44313725",
    "ANSIBrightCyanColor": "0.25882353 0.48235294 0.34509804",
    "ANSIBrightWhiteColor": "0.15686275 0.15686275 0.15686275",
    "BackgroundColor": "0.98431373 0.94509804 0.78039216",
    "TextColor": "0.31372549 0.28627451 0.27058824",
    "TextBoldColor": "0.31372549 0.28627451 0.27058824",
    "CursorColor": "0.31372549 0.28627451 0.27058824",
    "SelectionColor": "0.83529412 0.76862745 0.63137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox light, medium"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox light, medium.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
