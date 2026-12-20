#!/usr/bin/python3
# Circus for macOS Terminal
# License: MIT
# Scheme author: Stephan Boyer (https://github.com/stepchowfun) and Esther Wang (https://github.com/ewang12)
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
    "ANSIBlackColor": "0.12549020 0.12549020 0.12549020",
    "ANSIRedColor": "0.86274510 0.39607843 0.49019608",
    "ANSIGreenColor": "0.51764706 0.72549020 0.48627451",
    "ANSIYellowColor": "0.76470588 0.72941176 0.38823529",
    "ANSIBlueColor": "0.38823529 0.61960784 0.89411765",
    "ANSIMagentaColor": "0.72156863 0.53333333 0.88627451",
    "ANSICyanColor": "0.29411765 0.69411765 0.65490196",
    "ANSIWhiteColor": "0.50196078 0.50196078 0.50196078",
    "ANSIBrightBlackColor": "0.37254902 0.35294118 0.37647059",
    "ANSIBrightRedColor": "0.86274510 0.39607843 0.49019608",
    "ANSIBrightGreenColor": "0.51764706 0.72549020 0.48627451",
    "ANSIBrightYellowColor": "0.76470588 0.72941176 0.38823529",
    "ANSIBrightBlueColor": "0.38823529 0.61960784 0.89411765",
    "ANSIBrightMagentaColor": "0.72156863 0.53333333 0.88627451",
    "ANSIBrightCyanColor": "0.29411765 0.69411765 0.65490196",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.09803922 0.09803922 0.09803922",
    "TextColor": "0.65490196 0.65490196 0.65490196",
    "TextBoldColor": "0.65490196 0.65490196 0.65490196",
    "CursorColor": "0.65490196 0.65490196 0.65490196",
    "SelectionColor": "0.18823529 0.18823529 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Circus"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Circus.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
