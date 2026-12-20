#!/usr/bin/python3
# Mona Lisa for macOS Terminal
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
    "ANSIBlackColor": "0.20392157 0.10196078 0.05098039",
    "ANSIRedColor": "0.60784314 0.15686275 0.10588235",
    "ANSIGreenColor": "0.38431373 0.38039216 0.19607843",
    "ANSIYellowColor": "0.61960784 0.69803922 0.70196078",
    "ANSIBlueColor": "0.31764706 0.35686275 0.36078431",
    "ANSIMagentaColor": "0.60784314 0.11372549 0.16078431",
    "ANSICyanColor": "0.34509804 0.50196078 0.33725490",
    "ANSIWhiteColor": "0.96470588 0.84313725 0.36078431",
    "ANSIBrightBlackColor": "0.63529412 0.40392157 0.20392157",
    "ANSIBrightRedColor": "1.00000000 0.25882353 0.18823529",
    "ANSIBrightGreenColor": "0.70196078 0.69411765 0.38823529",
    "ANSIBrightYellowColor": "1.00000000 0.58431373 0.39607843",
    "ANSIBrightBlueColor": "0.61960784 0.69803922 0.70196078",
    "ANSIBrightMagentaColor": "1.00000000 0.35686275 0.41568627",
    "ANSIBrightCyanColor": "0.53725490 0.80000000 0.55686275",
    "ANSIBrightWhiteColor": "1.00000000 0.89803922 0.59215686",
    "BackgroundColor": "0.06666667 0.04313725 0.05098039",
    "TextColor": "0.85490196 0.69411765 0.30588235",
    "TextBoldColor": "0.85490196 0.69411765 0.30588235",
    "CursorColor": "0.85490196 0.69411765 0.30588235",
    "SelectionColor": "0.52941176 0.25882353 0.15294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mona Lisa"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mona Lisa.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
