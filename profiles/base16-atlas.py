#!/usr/bin/python3
# Atlas for macOS Terminal
# License: MIT
# Scheme author: Alex Lende (https://ajlende.com)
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
    "ANSIBlackColor": "0.00000000 0.21960784 0.30196078",
    "ANSIRedColor": "1.00000000 0.35294118 0.40392157",
    "ANSIGreenColor": "0.49803922 0.75294118 0.43137255",
    "ANSIYellowColor": "1.00000000 0.80000000 0.10588235",
    "ANSIBlueColor": "0.07843137 0.45490196 0.49411765",
    "ANSIMagentaColor": "0.60392157 0.43921569 0.64313725",
    "ANSICyanColor": "0.36470588 0.84313725 0.72549020",
    "ANSIWhiteColor": "0.90196078 0.90196078 0.86274510",
    "ANSIBrightBlackColor": "0.42352941 0.54509804 0.56862745",
    "ANSIBrightRedColor": "1.00000000 0.35294118 0.40392157",
    "ANSIBrightGreenColor": "0.49803922 0.75294118 0.43137255",
    "ANSIBrightYellowColor": "1.00000000 0.80000000 0.10588235",
    "ANSIBrightBlueColor": "0.07843137 0.45490196 0.49411765",
    "ANSIBrightMagentaColor": "0.60392157 0.43921569 0.64313725",
    "ANSIBrightCyanColor": "0.36470588 0.84313725 0.72549020",
    "ANSIBrightWhiteColor": "0.98039216 0.98039216 0.97254902",
    "BackgroundColor": "0.00000000 0.14901961 0.20784314",
    "TextColor": "0.63137255 0.63137255 0.60392157",
    "TextBoldColor": "0.63137255 0.63137255 0.60392157",
    "CursorColor": "0.63137255 0.63137255 0.60392157",
    "SelectionColor": "0.31764706 0.49803922 0.55294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atlas"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atlas.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
