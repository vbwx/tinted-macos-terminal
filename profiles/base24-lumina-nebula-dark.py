#!/usr/bin/python3
# Lumina Nebula Dark for macOS Terminal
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
    "ANSIBlackColor": "0.10196078 0.10980392 0.17254902",
    "ANSIRedColor": "0.83529412 0.43921569 0.40784314",
    "ANSIGreenColor": "0.56078431 0.86274510 0.72941176",
    "ANSIYellowColor": "0.95294118 0.75294118 0.52156863",
    "ANSIBlueColor": "0.77647059 0.83921569 0.90980392",
    "ANSIMagentaColor": "0.69019608 0.64313725 0.97254902",
    "ANSICyanColor": "0.53333333 0.82352941 0.85490196",
    "ANSIWhiteColor": "0.68235294 0.69019608 0.74509804",
    "ANSIBrightBlackColor": "0.17647059 0.18823529 0.25490196",
    "ANSIBrightRedColor": "0.88627451 0.57254902 0.54117647",
    "ANSIBrightGreenColor": "0.69019608 0.96078431 0.83529412",
    "ANSIBrightYellowColor": "1.00000000 0.87450980 0.72941176",
    "ANSIBrightBlueColor": "0.84705882 0.91764706 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.78431373 0.97647059",
    "ANSIBrightCyanColor": "0.63137255 0.92549020 0.96078431",
    "ANSIBrightWhiteColor": "0.86666667 0.88235294 0.92549020",
    "BackgroundColor": "0.08627451 0.09411765 0.14901961",
    "TextColor": "0.86666667 0.88235294 0.92549020",
    "TextBoldColor": "0.86666667 0.88235294 0.92549020",
    "CursorColor": "0.86666667 0.88235294 0.92549020",
    "SelectionColor": "0.14117647 0.14901961 0.21176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Nebula Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Nebula Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
