#!/usr/bin/python3
# Thayer Bright for macOS Terminal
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
    "ANSIBlackColor": "0.10588235 0.11372549 0.11764706",
    "ANSIRedColor": "0.97647059 0.14901961 0.44705882",
    "ANSIGreenColor": "0.30196078 0.96862745 0.25098039",
    "ANSIYellowColor": "0.24705882 0.47058824 1.00000000",
    "ANSIBlueColor": "0.14901961 0.33725490 0.83921569",
    "ANSIMagentaColor": "0.54901961 0.32941176 0.99607843",
    "ANSICyanColor": "0.21568627 0.78431373 0.70588235",
    "ANSIWhiteColor": "0.80000000 0.80000000 0.77647059",
    "ANSIBrightBlackColor": "0.43529412 0.44313725 0.43921569",
    "ANSIBrightRedColor": "1.00000000 0.34901961 0.58431373",
    "ANSIBrightGreenColor": "0.71372549 0.89019608 0.32941176",
    "ANSIBrightYellowColor": "0.99607843 0.92941176 0.42352941",
    "ANSIBrightBlueColor": "0.24705882 0.47058824 1.00000000",
    "ANSIBrightMagentaColor": "0.61960784 0.43529412 0.99607843",
    "ANSIBrightCyanColor": "0.13725490 0.80784314 0.83137255",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.94901961",
    "BackgroundColor": "0.10588235 0.11372549 0.11764706",
    "TextColor": "0.67843137 0.67843137 0.66274510",
    "TextBoldColor": "0.67843137 0.67843137 0.66274510",
    "CursorColor": "0.67843137 0.67843137 0.66274510",
    "SelectionColor": "0.31372549 0.32549020 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Thayer Bright"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Thayer Bright.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
