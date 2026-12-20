#!/usr/bin/python3
# Ultra Violet for macOS Terminal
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
    "ANSIBlackColor": "0.13725490 0.14901961 0.15686275",
    "ANSIRedColor": "1.00000000 0.00000000 0.56470588",
    "ANSIGreenColor": "0.70980392 1.00000000 0.00000000",
    "ANSIYellowColor": "0.49803922 0.92156863 1.00000000",
    "ANSIBlueColor": "0.27843137 0.87450980 0.98431373",
    "ANSIMagentaColor": "0.83921569 0.18823529 1.00000000",
    "ANSICyanColor": "0.05490196 1.00000000 0.73333333",
    "ANSIWhiteColor": "0.88235294 0.88235294 0.88235294",
    "ANSIBrightBlackColor": "0.50588235 0.51764706 0.51764706",
    "ANSIBrightRedColor": "0.98431373 0.34117647 0.70588235",
    "ANSIBrightGreenColor": "0.87058824 1.00000000 0.54509804",
    "ANSIBrightYellowColor": "0.92156863 0.87450980 0.52549020",
    "ANSIBrightBlueColor": "0.49803922 0.92156863 1.00000000",
    "ANSIBrightMagentaColor": "0.90196078 0.50588235 1.00000000",
    "ANSIBrightCyanColor": "0.40784314 0.98823529 0.82352941",
    "ANSIBrightWhiteColor": "0.97647059 0.97647059 0.95686275",
    "BackgroundColor": "0.14117647 0.15294118 0.15686275",
    "TextColor": "0.75686275 0.76078431 0.76078431",
    "TextBoldColor": "0.75686275 0.76078431 0.76078431",
    "CursorColor": "0.75686275 0.76078431 0.76078431",
    "SelectionColor": "0.38431373 0.39607843 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ultra Violet"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ultra Violet.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
