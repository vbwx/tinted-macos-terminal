#!/usr/bin/python3
# Ciapre for macOS Terminal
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
    "ANSIBlackColor": "0.09411765 0.09411765 0.09411765",
    "ANSIRedColor": "0.50196078 0.00000000 0.03529412",
    "ANSIGreenColor": "0.28235294 0.31764706 0.23137255",
    "ANSIYellowColor": "0.18431373 0.59215686 0.77647059",
    "ANSIBlueColor": "0.33725490 0.42745098 0.54901961",
    "ANSIMagentaColor": "0.44705882 0.29803922 0.48627451",
    "ANSICyanColor": "0.35686275 0.30980392 0.29019608",
    "ANSIWhiteColor": "0.67843137 0.63921569 0.49411765",
    "ANSIBrightBlackColor": "0.41960784 0.40784314 0.37254902",
    "ANSIBrightRedColor": "0.67058824 0.21960784 0.20392157",
    "ANSIBrightGreenColor": "0.65098039 0.65098039 0.36470588",
    "ANSIBrightYellowColor": "0.86274510 0.87058824 0.48235294",
    "ANSIBrightBlueColor": "0.18431373 0.59215686 0.77647059",
    "ANSIBrightMagentaColor": "0.82745098 0.18823529 0.37647059",
    "ANSIBrightCyanColor": "0.95294118 0.85490196 0.69411765",
    "ANSIBrightWhiteColor": "0.95294118 0.95294118 0.95294118",
    "BackgroundColor": "0.09411765 0.10980392 0.15294118",
    "TextColor": "0.59215686 0.56078431 0.45098039",
    "TextBoldColor": "0.59215686 0.56078431 0.45098039",
    "CursorColor": "0.59215686 0.56078431 0.45098039",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ciapre"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ciapre.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
