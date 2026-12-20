#!/usr/bin/python3
# Lumina Harbor Dark for macOS Terminal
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
    "ANSIBlackColor": "0.06666667 0.08235294 0.13725490",
    "ANSIRedColor": "0.81568627 0.45882353 0.42352941",
    "ANSIGreenColor": "0.60784314 0.84705882 0.70588235",
    "ANSIYellowColor": "0.91764706 0.80784314 0.54901961",
    "ANSIBlueColor": "0.56862745 0.77254902 0.91764706",
    "ANSIMagentaColor": "0.75686275 0.73333333 0.93725490",
    "ANSICyanColor": "0.56862745 0.81176471 0.83921569",
    "ANSIWhiteColor": "0.67450980 0.69411765 0.74117647",
    "ANSIBrightBlackColor": "0.13725490 0.15686275 0.21568627",
    "ANSIBrightRedColor": "0.87058824 0.58823529 0.55686275",
    "ANSIBrightGreenColor": "0.72549020 0.94509804 0.81568627",
    "ANSIBrightYellowColor": "1.00000000 0.89803922 0.66274510",
    "ANSIBrightBlueColor": "0.69411765 0.87058824 1.00000000",
    "ANSIBrightMagentaColor": "0.92156863 0.76862745 0.96078431",
    "ANSIBrightCyanColor": "0.66666667 0.91372549 0.94117647",
    "ANSIBrightWhiteColor": "0.86666667 0.88235294 0.92156863",
    "BackgroundColor": "0.05098039 0.06666667 0.11372549",
    "TextColor": "0.86666667 0.88235294 0.92156863",
    "TextBoldColor": "0.86666667 0.88235294 0.92156863",
    "CursorColor": "0.86666667 0.88235294 0.92156863",
    "SelectionColor": "0.10196078 0.12156863 0.17647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Harbor Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Harbor Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
