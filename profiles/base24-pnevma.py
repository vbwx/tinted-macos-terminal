#!/usr/bin/python3
# Pnevma for macOS Terminal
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
    "ANSIBlackColor": "0.18431373 0.18039216 0.17647059",
    "ANSIRedColor": "0.63921569 0.40000000 0.40000000",
    "ANSIGreenColor": "0.56470588 0.64705882 0.49019608",
    "ANSIYellowColor": "0.63137255 0.74117647 0.80784314",
    "ANSIBlueColor": "0.49803922 0.64705882 0.74117647",
    "ANSIMagentaColor": "0.78039216 0.61960784 0.76862745",
    "ANSICyanColor": "0.54117647 0.85882353 0.70588235",
    "ANSIWhiteColor": "0.81568627 0.81568627 0.81568627",
    "ANSIBrightBlackColor": "0.41960784 0.41568627 0.40392157",
    "ANSIBrightRedColor": "0.84313725 0.52941176 0.52941176",
    "ANSIBrightGreenColor": "0.68627451 0.74509804 0.63529412",
    "ANSIBrightYellowColor": "0.89411765 0.78823529 0.68627451",
    "ANSIBrightBlueColor": "0.63137255 0.74117647 0.80784314",
    "ANSIBrightMagentaColor": "0.84313725 0.74509804 0.85490196",
    "ANSIBrightCyanColor": "0.69411765 0.90588235 0.86666667",
    "ANSIBrightWhiteColor": "0.93725490 0.93725490 0.93725490",
    "BackgroundColor": "0.10980392 0.10980392 0.10980392",
    "TextColor": "0.68235294 0.68235294 0.67843137",
    "TextBoldColor": "0.68235294 0.68235294 0.67843137",
    "CursorColor": "0.68235294 0.68235294 0.67843137",
    "SelectionColor": "0.29019608 0.28235294 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pnevma"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pnevma.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
