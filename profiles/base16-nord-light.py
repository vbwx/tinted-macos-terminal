#!/usr/bin/python3
# Nord Light for macOS Terminal
# License: MIT
# Scheme author: threddast, based on fuxialexander&#39;s doom-nord-light-theme (Doom Emacs)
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
    "ANSIBlackColor": "0.76078431 0.81568627 0.90588235",
    "ANSIRedColor": "0.60000000 0.19607843 0.29411765",
    "ANSIGreenColor": "0.30980392 0.53725490 0.29803922",
    "ANSIYellowColor": "0.60392157 0.45882353 0.00000000",
    "ANSIBlueColor": "0.23137255 0.43137255 0.65882353",
    "ANSIMagentaColor": "0.59215686 0.21176471 0.35686275",
    "ANSICyanColor": "0.22352941 0.55686275 0.67450980",
    "ANSIWhiteColor": "0.23137255 0.25882353 0.32156863",
    "ANSIBrightBlackColor": "0.68235294 0.72941176 0.81176471",
    "ANSIBrightRedColor": "0.60000000 0.19607843 0.29411765",
    "ANSIBrightGreenColor": "0.30980392 0.53725490 0.29803922",
    "ANSIBrightYellowColor": "0.60392157 0.45882353 0.00000000",
    "ANSIBrightBlueColor": "0.23137255 0.43137255 0.65882353",
    "ANSIBrightMagentaColor": "0.59215686 0.21176471 0.35686275",
    "ANSIBrightCyanColor": "0.22352941 0.55686275 0.67450980",
    "ANSIBrightWhiteColor": "0.16078431 0.51372549 0.55294118",
    "BackgroundColor": "0.89803922 0.91372549 0.94117647",
    "TextColor": "0.18039216 0.20392157 0.25098039",
    "TextBoldColor": "0.18039216 0.20392157 0.25098039",
    "CursorColor": "0.18039216 0.20392157 0.25098039",
    "SelectionColor": "0.72156863 0.77254902 0.85882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Nord Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Nord Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
