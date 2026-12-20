#!/usr/bin/python3
# Pastelón de Amarillos Dark for macOS Terminal
# License: MIT
# Scheme author: Richard Martinez (https://sonofmartinus.com)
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
    "ANSIBlackColor": "0.16470588 0.07843137 0.14117647",
    "ANSIRedColor": "1.00000000 0.39215686 0.41568627",
    "ANSIGreenColor": "0.23529412 0.79607843 0.51372549",
    "ANSIYellowColor": "1.00000000 0.78431373 0.29019608",
    "ANSIBlueColor": "0.35294118 0.62352941 0.90196078",
    "ANSIMagentaColor": "0.85098039 0.47058824 0.81176471",
    "ANSICyanColor": "0.20784314 0.76862745 0.71372549",
    "ANSIWhiteColor": "1.00000000 0.92156863 0.77254902",
    "ANSIBrightBlackColor": "0.62745098 0.45490196 0.48627451",
    "ANSIBrightRedColor": "1.00000000 0.39215686 0.41568627",
    "ANSIBrightGreenColor": "0.23529412 0.79607843 0.51372549",
    "ANSIBrightYellowColor": "1.00000000 0.78431373 0.29019608",
    "ANSIBrightBlueColor": "0.35294118 0.62352941 0.90196078",
    "ANSIBrightMagentaColor": "0.85098039 0.47058824 0.81176471",
    "ANSIBrightCyanColor": "0.20784314 0.76862745 0.71372549",
    "ANSIBrightWhiteColor": "1.00000000 0.96862745 0.90196078",
    "BackgroundColor": "0.09411765 0.05098039 0.09411765",
    "TextColor": "1.00000000 0.87843137 0.63921569",
    "TextBoldColor": "1.00000000 0.87843137 0.63921569",
    "CursorColor": "1.00000000 0.87843137 0.63921569",
    "SelectionColor": "0.26274510 0.12549020 0.19215686"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pastelón de Amarillos Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pastelón de Amarillos Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
