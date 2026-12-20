#!/usr/bin/python3
# Github Light Colorblind for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.96470588 0.97254902 0.98039216",
    "ANSIRedColor": "0.73725490 0.29803922 0.00000000",
    "ANSIGreenColor": "0.01960784 0.31372549 0.68235294",
    "ANSIYellowColor": "0.60392157 0.40392157 0.00000000",
    "ANSIBlueColor": "0.03529412 0.41176471 0.85490196",
    "ANSIMagentaColor": "0.50980392 0.31372549 0.87450980",
    "ANSICyanColor": "0.10588235 0.48627451 0.51372549",
    "ANSIWhiteColor": "0.14509804 0.16078431 0.18039216",
    "ANSIBrightBlackColor": "0.50588235 0.54509804 0.59607843",
    "ANSIBrightRedColor": "0.58431373 0.21960784 0.00000000",
    "ANSIBrightGreenColor": "0.03529412 0.41176471 0.85490196",
    "ANSIBrightYellowColor": "0.38823529 0.23529412 0.00392157",
    "ANSIBrightBlueColor": "0.12941176 0.54509804 1.00000000",
    "ANSIBrightMagentaColor": "0.64313725 0.45882353 0.97647059",
    "ANSIBrightCyanColor": "0.19215686 0.57254902 0.66666667",
    "ANSIBrightWhiteColor": "0.12156863 0.13725490 0.15686275",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.27058824 0.29803922 0.32941176",
    "TextBoldColor": "0.27058824 0.29803922 0.32941176",
    "CursorColor": "0.27058824 0.29803922 0.32941176",
    "SelectionColor": "0.81960784 0.85098039 0.87843137"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Light Colorblind"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Light Colorblind.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
