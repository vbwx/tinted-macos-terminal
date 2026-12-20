#!/usr/bin/python3
# Breeze for macOS Terminal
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
    "ANSIBlackColor": "0.19215686 0.21176471 0.23137255",
    "ANSIRedColor": "0.92941176 0.08235294 0.08235294",
    "ANSIGreenColor": "0.06666667 0.81960784 0.08627451",
    "ANSIYellowColor": "0.23921569 0.68235294 0.91372549",
    "ANSIBlueColor": "0.11372549 0.60000000 0.95294118",
    "ANSIMagentaColor": "0.60784314 0.34901961 0.71372549",
    "ANSICyanColor": "0.10196078 0.73725490 0.61176471",
    "ANSIWhiteColor": "0.93725490 0.94117647 0.94509804",
    "ANSIBrightBlackColor": "0.60784314 0.64705882 0.65098039",
    "ANSIBrightRedColor": "0.75294118 0.22352941 0.16862745",
    "ANSIBrightGreenColor": "0.10980392 0.86274510 0.60392157",
    "ANSIBrightYellowColor": "0.99215686 0.73725490 0.29411765",
    "ANSIBrightBlueColor": "0.23921569 0.68235294 0.91372549",
    "ANSIBrightMagentaColor": "0.55686275 0.26666667 0.67843137",
    "ANSIBrightCyanColor": "0.08627451 0.62745098 0.52156863",
    "ANSIBrightWhiteColor": "0.98823529 0.98823529 0.98823529",
    "BackgroundColor": "0.19215686 0.21176471 0.23137255",
    "TextColor": "0.82745098 0.84313725 0.84705882",
    "TextBoldColor": "0.82745098 0.84313725 0.84705882",
    "CursorColor": "0.82745098 0.84313725 0.84705882",
    "SelectionColor": "0.49803922 0.54901961 0.55294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Breeze"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Breeze.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
