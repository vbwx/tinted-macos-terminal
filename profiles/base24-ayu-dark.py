#!/usr/bin/python3
# Ayu Dark for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming), Ayu Theme (https://github.com/ayu-theme)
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
    "ANSIBlackColor": "0.07450980 0.09019608 0.12941176",
    "ANSIRedColor": "0.94117647 0.44313725 0.47058824",
    "ANSIGreenColor": "0.66666667 0.85098039 0.29803922",
    "ANSIYellowColor": "1.00000000 0.70588235 0.32941176",
    "ANSIBlueColor": "0.34901961 0.76078431 1.00000000",
    "ANSIMagentaColor": "0.82352941 0.65098039 1.00000000",
    "ANSICyanColor": "0.58431373 0.90196078 0.79607843",
    "ANSIWhiteColor": "0.92549020 0.90980392 0.85882353",
    "ANSIBrightBlackColor": "0.24313725 0.29411765 0.34901961",
    "ANSIBrightRedColor": "0.94901961 0.42745098 0.47058824",
    "ANSIBrightGreenColor": "0.49803922 0.85098039 0.38431373",
    "ANSIBrightYellowColor": "0.90196078 0.71372549 0.45098039",
    "ANSIBrightBlueColor": "0.45098039 0.72156863 1.00000000",
    "ANSIBrightMagentaColor": "0.86666667 0.73725490 1.00000000",
    "ANSIBrightCyanColor": "0.22352941 0.72941176 0.90196078",
    "ANSIBrightWhiteColor": "0.94901961 0.94117647 0.90588235",
    "BackgroundColor": "0.04313725 0.05490196 0.07843137",
    "TextColor": "0.90196078 0.88235294 0.81176471",
    "TextBoldColor": "0.90196078 0.88235294 0.81176471",
    "CursorColor": "0.90196078 0.88235294 0.81176471",
    "SelectionColor": "0.12549020 0.13333333 0.16078431"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ayu Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ayu Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
