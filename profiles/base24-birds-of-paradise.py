#!/usr/bin/python3
# Birds Of Paradise for macOS Terminal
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
    "ANSIBlackColor": "0.34117647 0.23921569 0.14509804",
    "ANSIRedColor": "0.74509804 0.17647059 0.14901961",
    "ANSIGreenColor": "0.41960784 0.62745098 0.54117647",
    "ANSIYellowColor": "0.72156863 0.82745098 0.92941176",
    "ANSIBlueColor": "0.35294118 0.52549020 0.67450980",
    "ANSIMagentaColor": "0.67058824 0.50196078 0.65098039",
    "ANSICyanColor": "0.45490196 0.64705882 0.67450980",
    "ANSIWhiteColor": "0.87450980 0.85490196 0.71764706",
    "ANSIBrightBlackColor": "0.67058824 0.52549020 0.39215686",
    "ANSIBrightRedColor": "0.90980392 0.27058824 0.14901961",
    "ANSIBrightGreenColor": "0.58039216 0.84313725 0.72941176",
    "ANSIBrightYellowColor": "0.81568627 0.81568627 0.30980392",
    "ANSIBrightBlueColor": "0.72156863 0.82745098 0.92941176",
    "ANSIBrightMagentaColor": "0.81568627 0.61568627 0.79215686",
    "ANSIBrightCyanColor": "0.57254902 0.80784314 0.83921569",
    "ANSIBrightWhiteColor": "1.00000000 0.97647059 0.83137255",
    "BackgroundColor": "0.16470588 0.11764706 0.11372549",
    "TextColor": "0.80392157 0.74509804 0.60784314",
    "TextBoldColor": "0.80392157 0.74509804 0.60784314",
    "CursorColor": "0.80392157 0.74509804 0.60784314",
    "SelectionColor": "0.60392157 0.41960784 0.28627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Birds Of Paradise"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Birds Of Paradise.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
