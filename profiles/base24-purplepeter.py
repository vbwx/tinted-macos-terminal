#!/usr/bin/python3
# Purplepeter for macOS Terminal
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
    "ANSIBlackColor": "0.03921569 0.01568627 0.12156863",
    "ANSIRedColor": "1.00000000 0.47058824 0.42352941",
    "ANSIGreenColor": "0.59607843 0.70588235 0.50588235",
    "ANSIYellowColor": "0.47450980 0.85490196 0.92941176",
    "ANSIBlueColor": "0.40000000 0.85098039 0.93725490",
    "ANSIMagentaColor": "0.90196078 0.55686275 0.80392157",
    "ANSICyanColor": "0.72549020 0.54901961 1.00000000",
    "ANSIWhiteColor": "1.00000000 0.72941176 0.50588235",
    "ANSIBrightBlackColor": "0.29411765 0.21176471 0.22352941",
    "ANSIBrightRedColor": "0.97254902 0.62352941 0.57254902",
    "ANSIBrightGreenColor": "0.70588235 0.74117647 0.55686275",
    "ANSIBrightYellowColor": "0.94509804 0.91372549 0.74901961",
    "ANSIBrightBlueColor": "0.47450980 0.85490196 0.92941176",
    "ANSIBrightMagentaColor": "0.72549020 0.56862745 0.83137255",
    "ANSIBrightCyanColor": "0.62745098 0.62745098 0.83921569",
    "ANSIBrightWhiteColor": "0.72549020 0.68235294 0.82745098",
    "BackgroundColor": "0.16470588 0.10196078 0.29019608",
    "TextColor": "0.76470588 0.55686275 0.41176471",
    "TextBoldColor": "0.76470588 0.55686275 0.41176471",
    "CursorColor": "0.76470588 0.55686275 0.41176471",
    "SelectionColor": "0.06274510 0.04313725 0.13333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Purplepeter"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Purplepeter.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
