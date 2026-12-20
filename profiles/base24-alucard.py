#!/usr/bin/python3
# Alucard for macOS Terminal
# License: MIT
# Scheme author: clach04 (https://github.com/clach04)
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
    "ANSIBlackColor": "0.80784314 0.80000000 0.75294118",
    "ANSIRedColor": "0.79607843 0.22745098 0.16470588",
    "ANSIGreenColor": "0.07843137 0.44313725 0.03921569",
    "ANSIYellowColor": "0.51764706 0.43137255 0.08235294",
    "ANSIBlueColor": "0.39215686 0.29019608 0.78823529",
    "ANSIMagentaColor": "0.63921569 0.07843137 0.30196078",
    "ANSICyanColor": "0.01176471 0.41568627 0.58823529",
    "ANSIWhiteColor": "0.12156863 0.12156863 0.12156863",
    "ANSIBrightBlackColor": "0.42352941 0.40000000 0.29411765",
    "ANSIBrightRedColor": "0.84313725 0.29803922 0.23921569",
    "ANSIBrightGreenColor": "0.09803922 0.55294118 0.04705882",
    "ANSIBrightYellowColor": "0.61960784 0.51764706 0.10196078",
    "ANSIBrightBlueColor": "0.47058824 0.38431373 0.81568627",
    "ANSIBrightMagentaColor": "0.74901961 0.09411765 0.35294118",
    "ANSIBrightCyanColor": "0.01568627 0.49803922 0.70588235",
    "ANSIBrightWhiteColor": "0.17254902 0.16862745 0.19215686",
    "BackgroundColor": "1.00000000 0.98431373 0.92156863",
    "TextColor": "0.12156863 0.12156863 0.12156863",
    "TextBoldColor": "0.12156863 0.12156863 0.12156863",
    "CursorColor": "0.12156863 0.12156863 0.12156863",
    "SelectionColor": "0.81176471 0.81176471 0.87058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Alucard"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Alucard.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
