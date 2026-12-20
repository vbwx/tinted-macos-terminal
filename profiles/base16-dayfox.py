#!/usr/bin/python3
# dayfox for macOS Terminal
# License: MIT
# Scheme author: EdenEast (https://github.com/EdenEast)
# Scheme system: base16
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.85882353 0.81960784 0.86666667",
    "ANSIRedColor": "0.64705882 0.13333333 0.18431373",
    "ANSIGreenColor": "0.22352941 0.40784314 0.27843137",
    "ANSIYellowColor": "0.67450980 0.32941176 0.00784314",
    "ANSIBlueColor": "0.15686275 0.28235294 0.66274510",
    "ANSIMagentaColor": "0.43137255 0.20000000 0.80784314",
    "ANSICyanColor": "0.15686275 0.47450980 0.50196078",
    "ANSIWhiteColor": "0.39215686 0.24705882 0.38039216",
    "ANSIBrightBlackColor": "0.32549020 0.29803922 0.27058824",
    "ANSIBrightRedColor": "0.64705882 0.13333333 0.18431373",
    "ANSIBrightGreenColor": "0.22352941 0.40784314 0.27843137",
    "ANSIBrightYellowColor": "0.67450980 0.32941176 0.00784314",
    "ANSIBrightBlueColor": "0.15686275 0.28235294 0.66274510",
    "ANSIBrightMagentaColor": "0.43137255 0.20000000 0.80784314",
    "ANSIBrightCyanColor": "0.15686275 0.47450980 0.50196078",
    "ANSIBrightWhiteColor": "0.95686275 0.92549020 0.90196078",
    "BackgroundColor": "0.96470588 0.94901961 0.93333333",
    "TextColor": "0.23921569 0.16862745 0.35294118",
    "TextBoldColor": "0.23921569 0.16862745 0.35294118",
    "CursorColor": "0.23921569 0.16862745 0.35294118",
    "SelectionColor": "0.82745098 0.78039216 0.73333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "dayfox"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "dayfox.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
