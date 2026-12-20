#!/usr/bin/python3
# tarot for macOS Terminal
# License: MIT
# Scheme author: ed (https://codeberg.org/ed)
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
    "ANSIBlackColor": "0.16470588 0.08235294 0.23529412",
    "ANSIRedColor": "0.77254902 0.19607843 0.32549020",
    "ANSIGreenColor": "0.65098039 0.55686275 0.35294118",
    "ANSIYellowColor": "1.00000000 0.39607843 0.39607843",
    "ANSIBlueColor": "0.43137255 0.37647059 0.50196078",
    "ANSIMagentaColor": "0.64313725 0.34117647 0.50980392",
    "ANSICyanColor": "0.54901961 0.59215686 0.52156863",
    "ANSIWhiteColor": "0.76862745 0.40784314 0.42745098",
    "ANSIBrightBlackColor": "0.45490196 0.19215686 0.41960784",
    "ANSIBrightRedColor": "0.77254902 0.19607843 0.32549020",
    "ANSIBrightGreenColor": "0.65098039 0.55686275 0.35294118",
    "ANSIBrightYellowColor": "1.00000000 0.39607843 0.39607843",
    "ANSIBrightBlueColor": "0.43137255 0.37647059 0.50196078",
    "ANSIBrightMagentaColor": "0.64313725 0.34117647 0.50980392",
    "ANSIBrightCyanColor": "0.54901961 0.59215686 0.52156863",
    "ANSIBrightWhiteColor": "0.86274510 0.56078431 0.48627451",
    "BackgroundColor": "0.05490196 0.03529412 0.11372549",
    "TextColor": "0.66666667 0.33333333 0.43529412",
    "TextBoldColor": "0.66666667 0.33333333 0.43529412",
    "CursorColor": "0.66666667 0.33333333 0.43529412",
    "SelectionColor": "0.29411765 0.12549020 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "tarot"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "tarot.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
