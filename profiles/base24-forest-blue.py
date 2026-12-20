#!/usr/bin/python3
# Forest Blue for macOS Terminal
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
    "ANSIBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIRedColor": "0.97254902 0.50588235 0.55686275",
    "ANSIGreenColor": "0.57254902 0.82745098 0.63529412",
    "ANSIYellowColor": "0.22352941 0.65490196 0.63529412",
    "ANSIBlueColor": "0.55686275 0.81568627 0.80784314",
    "ANSIMagentaColor": "0.36862745 0.27450980 0.54901961",
    "ANSICyanColor": "0.19215686 0.39607843 0.54901961",
    "ANSIWhiteColor": "0.88627451 0.84705882 0.80392157",
    "ANSIBrightBlackColor": "0.40000000 0.38823529 0.38039216",
    "ANSIBrightRedColor": "0.98431373 0.23921569 0.40000000",
    "ANSIBrightGreenColor": "0.41960784 0.70588235 0.55294118",
    "ANSIBrightYellowColor": "0.18431373 0.78431373 0.34901961",
    "ANSIBrightBlueColor": "0.22352941 0.65490196 0.63529412",
    "ANSIBrightMagentaColor": "0.49411765 0.38431373 0.70196078",
    "ANSIBrightCyanColor": "0.37647059 0.58823529 0.74901961",
    "ANSIBrightWhiteColor": "0.88627451 0.84705882 0.80392157",
    "BackgroundColor": "0.01960784 0.08235294 0.09803922",
    "TextColor": "0.72156863 0.69411765 0.66274510",
    "TextBoldColor": "0.72156863 0.69411765 0.66274510",
    "CursorColor": "0.72156863 0.69411765 0.66274510",
    "SelectionColor": "0.23921569 0.23921569 0.23921569"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Forest Blue"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Forest Blue.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
