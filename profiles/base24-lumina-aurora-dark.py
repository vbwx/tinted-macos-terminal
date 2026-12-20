#!/usr/bin/python3
# Lumina Aurora Dark for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.02352941 0.09019608 0.09019608",
    "ANSIRedColor": "0.84705882 0.43529412 0.40000000",
    "ANSIGreenColor": "0.42352941 0.84313725 0.61568627",
    "ANSIYellowColor": "0.91372549 0.83137255 0.52941176",
    "ANSIBlueColor": "0.77254902 0.84705882 0.92941176",
    "ANSIMagentaColor": "0.74901961 0.61960784 0.94509804",
    "ANSICyanColor": "0.51764706 0.82352941 0.85882353",
    "ANSIWhiteColor": "0.65490196 0.70588235 0.70588235",
    "ANSIBrightBlackColor": "0.09411765 0.16470588 0.16470588",
    "ANSIBrightRedColor": "0.89803922 0.57254902 0.53725490",
    "ANSIBrightGreenColor": "0.65490196 0.91764706 0.76078431",
    "ANSIBrightYellowColor": "1.00000000 0.90588235 0.56862745",
    "ANSIBrightBlueColor": "0.84313725 0.91764706 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.78823529 0.97647059",
    "ANSIBrightCyanColor": "0.61568627 0.92549020 0.96470588",
    "ANSIBrightWhiteColor": "0.83921569 0.89019608 0.88627451",
    "BackgroundColor": "0.01568627 0.07058824 0.07058824",
    "TextColor": "0.83921569 0.89019608 0.88627451",
    "TextBoldColor": "0.83921569 0.89019608 0.88627451",
    "CursorColor": "0.83921569 0.89019608 0.88627451",
    "SelectionColor": "0.05882353 0.12549020 0.12549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Aurora Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Aurora Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
