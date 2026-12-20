#!/usr/bin/python3
# Lumina Olive Dark for macOS Terminal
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
    "ANSIBlackColor": "0.12156863 0.12549020 0.05882353",
    "ANSIRedColor": "0.82745098 0.44705882 0.41568627",
    "ANSIGreenColor": "0.70980392 0.83529412 0.77647059",
    "ANSIYellowColor": "0.92156863 0.76078431 0.48627451",
    "ANSIBlueColor": "0.63529412 0.76862745 0.94117647",
    "ANSIMagentaColor": "0.75294118 0.72941176 0.94901961",
    "ANSICyanColor": "0.54509804 0.81176471 0.84313725",
    "ANSIWhiteColor": "0.69411765 0.69803922 0.64705882",
    "ANSIBrightBlackColor": "0.19607843 0.20392157 0.13333333",
    "ANSIBrightRedColor": "0.87843137 0.57647059 0.54901961",
    "ANSIBrightGreenColor": "0.70980392 0.96862745 0.85490196",
    "ANSIBrightYellowColor": "1.00000000 0.87058824 0.65490196",
    "ANSIBrightBlueColor": "0.76862745 0.86666667 1.00000000",
    "ANSIBrightMagentaColor": "0.94117647 0.73333333 0.92156863",
    "ANSIBrightCyanColor": "0.63921569 0.91372549 0.94901961",
    "ANSIBrightWhiteColor": "0.88235294 0.87450980 0.80784314",
    "BackgroundColor": "0.10196078 0.10588235 0.04705882",
    "TextColor": "0.88235294 0.87450980 0.80784314",
    "TextBoldColor": "0.88235294 0.87450980 0.80784314",
    "CursorColor": "0.88235294 0.87450980 0.80784314",
    "SelectionColor": "0.15686275 0.16078431 0.09411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Olive Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Olive Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
