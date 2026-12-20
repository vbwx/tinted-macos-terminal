#!/usr/bin/python3
# Marrakesh for macOS Terminal
# License: MIT
# Scheme author: Alexandre Gavioli (http://github.com/Alexx2/)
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
    "ANSIBlackColor": "0.18823529 0.18039216 0.00000000",
    "ANSIRedColor": "0.76470588 0.32549020 0.34901961",
    "ANSIGreenColor": "0.09411765 0.59215686 0.30588235",
    "ANSIYellowColor": "0.65882353 0.51372549 0.22352941",
    "ANSIBlueColor": "0.27843137 0.48627451 0.63137255",
    "ANSIMagentaColor": "0.53333333 0.40784314 0.70196078",
    "ANSICyanColor": "0.45882353 0.65490196 0.21960784",
    "ANSIWhiteColor": "0.80000000 0.76470588 0.47843137",
    "ANSIBrightBlackColor": "0.42352941 0.40784314 0.13725490",
    "ANSIBrightRedColor": "0.76470588 0.32549020 0.34901961",
    "ANSIBrightGreenColor": "0.09411765 0.59215686 0.30588235",
    "ANSIBrightYellowColor": "0.65882353 0.51372549 0.22352941",
    "ANSIBrightBlueColor": "0.27843137 0.48627451 0.63137255",
    "ANSIBrightMagentaColor": "0.53333333 0.40784314 0.70196078",
    "ANSIBrightCyanColor": "0.45882353 0.65490196 0.21960784",
    "ANSIBrightWhiteColor": "0.98039216 0.94117647 0.64705882",
    "BackgroundColor": "0.12549020 0.08627451 0.00784314",
    "TextColor": "0.58039216 0.55686275 0.28235294",
    "TextBoldColor": "0.58039216 0.55686275 0.28235294",
    "CursorColor": "0.58039216 0.55686275 0.28235294",
    "SelectionColor": "0.37254902 0.35686275 0.09019608"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Marrakesh"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Marrakesh.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
