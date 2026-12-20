#!/usr/bin/python3
# eris for macOS Terminal
# License: MIT
# Scheme author: ed (https://codeberg.org/ed), Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.07450980 0.07450980 0.22745098",
    "ANSIRedColor": "0.96862745 0.40784314 0.63921569",
    "ANSIGreenColor": "0.63529412 0.98039216 0.65882353",
    "ANSIYellowColor": "0.96862745 0.83921569 0.40784314",
    "ANSIBlueColor": "0.14509804 0.56078431 0.76862745",
    "ANSIMagentaColor": "0.76470588 0.40784314 0.96862745",
    "ANSICyanColor": "0.63529412 0.98039216 0.94117647",
    "ANSIWhiteColor": "0.47450980 0.52549020 0.77254902",
    "ANSIBrightBlackColor": "0.20000000 0.21568627 0.45098039",
    "ANSIBrightRedColor": "0.96862745 0.40784314 0.63921569",
    "ANSIBrightGreenColor": "0.63529412 0.98039216 0.65882353",
    "ANSIBrightYellowColor": "0.96862745 0.83921569 0.40784314",
    "ANSIBrightBlueColor": "0.14509804 0.56078431 0.76862745",
    "ANSIBrightMagentaColor": "0.76470588 0.40784314 0.96862745",
    "ANSIBrightCyanColor": "0.63529412 0.98039216 0.94117647",
    "ANSIBrightWhiteColor": "0.60392157 0.66666667 0.89803922",
    "BackgroundColor": "0.03921569 0.03529412 0.12549020",
    "TextColor": "0.37647059 0.41960784 0.67450980",
    "TextBoldColor": "0.37647059 0.41960784 0.67450980",
    "CursorColor": "0.37647059 0.41960784 0.67450980",
    "SelectionColor": "0.13725490 0.14509804 0.35294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "eris"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "eris.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
