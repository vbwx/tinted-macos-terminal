#!/usr/bin/python3
# Dracula for macOS Terminal
# License: MIT
# Scheme author: clach04 (https://github.com/clach04)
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
    "ANSIBlackColor": "0.12941176 0.13333333 0.17254902",
    "ANSIRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIGreenColor": "0.31372549 0.98039216 0.48235294",
    "ANSIYellowColor": "0.94509804 0.98039216 0.54901961",
    "ANSIBlueColor": "0.74117647 0.57647059 0.97647059",
    "ANSIMagentaColor": "1.00000000 0.47450980 0.77647059",
    "ANSICyanColor": "0.54509804 0.91372549 0.99215686",
    "ANSIWhiteColor": "0.97254902 0.97254902 0.94901961",
    "ANSIBrightBlackColor": "0.38431373 0.44705882 0.64313725",
    "ANSIBrightRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIBrightGreenColor": "0.31372549 0.98039216 0.48235294",
    "ANSIBrightYellowColor": "0.94509804 0.98039216 0.54901961",
    "ANSIBrightBlueColor": "0.74117647 0.57647059 0.97647059",
    "ANSIBrightMagentaColor": "1.00000000 0.47450980 0.77647059",
    "ANSIBrightCyanColor": "0.54509804 0.91372549 0.99215686",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.15686275 0.16470588 0.21176471",
    "TextColor": "0.97254902 0.97254902 0.94901961",
    "TextBoldColor": "0.97254902 0.97254902 0.94901961",
    "CursorColor": "0.97254902 0.97254902 0.94901961",
    "SelectionColor": "0.26666667 0.27843137 0.35294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Dracula"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Dracula.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
