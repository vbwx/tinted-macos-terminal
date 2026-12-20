#!/usr/bin/python3
# Stranger Theme Dimension X for macOS Terminal
# License: MIT
# Scheme author: Stranger Theme (https://github.com/stranger-theme/stranger-theme)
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
    "ANSIBlackColor": "0.19607843 0.18039216 0.18039216",
    "ANSIRedColor": "1.00000000 0.41960784 0.41960784",
    "ANSIGreenColor": "0.56078431 0.68235294 0.49411765",
    "ANSIYellowColor": "0.81960784 0.60392157 0.40000000",
    "ANSIBlueColor": "0.77647059 0.47058824 0.86666667",
    "ANSIMagentaColor": "1.00000000 0.33333333 0.66666667",
    "ANSICyanColor": "0.49803922 0.70980392 0.69019608",
    "ANSIWhiteColor": "0.95686275 0.88235294 0.88235294",
    "ANSIBrightBlackColor": "0.60392157 0.48627451 0.48627451",
    "ANSIBrightRedColor": "1.00000000 0.53725490 0.53725490",
    "ANSIBrightGreenColor": "0.67843137 0.80000000 0.61176471",
    "ANSIBrightYellowColor": "0.93725490 0.72156863 0.51764706",
    "ANSIBrightBlueColor": "0.89411765 0.58823529 0.98431373",
    "ANSIBrightMagentaColor": "1.00000000 0.45098039 0.78431373",
    "ANSIBrightCyanColor": "0.61568627 0.82745098 0.80784314",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.11764706 0.10196078 0.10196078",
    "TextColor": "0.90980392 0.83529412 0.83529412",
    "TextBoldColor": "0.90980392 0.83529412 0.83529412",
    "CursorColor": "0.90980392 0.83529412 0.83529412",
    "SelectionColor": "0.32156863 0.20784314 0.20784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stranger Theme Dimension X"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stranger Theme Dimension X.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
