#!/usr/bin/python3
# Penumbra Dark Contrast Plus Plus for macOS Terminal
# License: MIT
# Scheme author: Neal McKee (https://github.com/nealmckee/penumbra)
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
    "ANSIBlackColor": "0.10588235 0.11764706 0.13725490",
    "ANSIRedColor": "0.88235294 0.46666667 0.50980392",
    "ANSIGreenColor": "0.38431373 0.69019608 0.42352941",
    "ANSIYellowColor": "0.70588235 0.65490196 0.14117647",
    "ANSIBlueColor": "0.00000000 0.61960784 0.85882353",
    "ANSIMagentaColor": "0.54117647 0.56470588 0.83137255",
    "ANSICyanColor": "0.00000000 0.65882353 0.64313725",
    "ANSIWhiteColor": "0.76078431 0.75294118 0.74117647",
    "ANSIBrightBlackColor": "0.34117647 0.35686275 0.38431373",
    "ANSIBrightRedColor": "0.88235294 0.46666667 0.50980392",
    "ANSIBrightGreenColor": "0.38431373 0.69019608 0.42352941",
    "ANSIBrightYellowColor": "0.70588235 0.65490196 0.14117647",
    "ANSIBrightBlueColor": "0.00000000 0.61960784 0.85882353",
    "ANSIBrightMagentaColor": "0.74509804 0.49803922 0.76862745",
    "ANSIBrightCyanColor": "0.00000000 0.65882353 0.64313725",
    "ANSIBrightWhiteColor": "0.93333333 0.90980392 0.86666667",
    "BackgroundColor": "0.06274510 0.07450980 0.09019608",
    "TextColor": "0.66274510 0.66274510 0.66274510",
    "TextBoldColor": "0.66274510 0.66274510 0.66274510",
    "CursorColor": "0.66274510 0.66274510 0.66274510",
    "SelectionColor": "0.22352941 0.23529412 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Penumbra Dark Contrast Plus Plus"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Penumbra Dark Contrast Plus Plus.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
