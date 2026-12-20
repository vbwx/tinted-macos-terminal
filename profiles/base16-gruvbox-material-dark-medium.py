#!/usr/bin/python3
# Gruvbox Material Dark, Medium for macOS Terminal
# License: MIT
# Scheme author: Mayush Kumar (https://github.com/MayushKumar), sainnhe (https://github.com/sainnhe/gruvbox-material-vscode)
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
    "ANSIBlackColor": "0.19607843 0.18823529 0.18431373",
    "ANSIRedColor": "0.91764706 0.41176471 0.38431373",
    "ANSIGreenColor": "0.66274510 0.71372549 0.39607843",
    "ANSIYellowColor": "0.84705882 0.65098039 0.34117647",
    "ANSIBlueColor": "0.49019608 0.68235294 0.63921569",
    "ANSIMagentaColor": "0.82745098 0.52549020 0.60784314",
    "ANSICyanColor": "0.53725490 0.70588235 0.50980392",
    "ANSIWhiteColor": "0.92156863 0.85882353 0.69803922",
    "ANSIBrightBlackColor": "0.40000000 0.36078431 0.32941176",
    "ANSIBrightRedColor": "0.91764706 0.41176471 0.38431373",
    "ANSIBrightGreenColor": "0.66274510 0.71372549 0.39607843",
    "ANSIBrightYellowColor": "0.84705882 0.65098039 0.34117647",
    "ANSIBrightBlueColor": "0.49019608 0.68235294 0.63921569",
    "ANSIBrightMagentaColor": "0.82745098 0.52549020 0.60784314",
    "ANSIBrightCyanColor": "0.53725490 0.70588235 0.50980392",
    "ANSIBrightWhiteColor": "0.98431373 0.94509804 0.78039216",
    "BackgroundColor": "0.16078431 0.15686275 0.15686275",
    "TextColor": "0.86666667 0.78039216 0.63137255",
    "TextBoldColor": "0.86666667 0.78039216 0.63137255",
    "CursorColor": "0.86666667 0.78039216 0.63137255",
    "SelectionColor": "0.31372549 0.28627451 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox Material Dark, Medium"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox Material Dark, Medium.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
