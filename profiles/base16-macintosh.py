#!/usr/bin/python3
# Macintosh for macOS Terminal
# License: MIT
# Scheme author: Rebecca Bettencourt (http://www.kreativekorp.com)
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
    "ANSIBlackColor": "0.25098039 0.25098039 0.25098039",
    "ANSIRedColor": "0.86666667 0.03529412 0.02745098",
    "ANSIGreenColor": "0.12156863 0.71764706 0.07843137",
    "ANSIYellowColor": "0.98431373 0.95294118 0.01960784",
    "ANSIBlueColor": "0.00000000 0.00000000 0.82745098",
    "ANSIMagentaColor": "0.27843137 0.00000000 0.64705882",
    "ANSICyanColor": "0.00784314 0.67058824 0.91764706",
    "ANSIWhiteColor": "0.75294118 0.75294118 0.75294118",
    "ANSIBrightBlackColor": "0.50196078 0.50196078 0.50196078",
    "ANSIBrightRedColor": "0.86666667 0.03529412 0.02745098",
    "ANSIBrightGreenColor": "0.12156863 0.71764706 0.07843137",
    "ANSIBrightYellowColor": "0.98431373 0.95294118 0.01960784",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 0.82745098",
    "ANSIBrightMagentaColor": "0.27843137 0.00000000 0.64705882",
    "ANSIBrightCyanColor": "0.00784314 0.67058824 0.91764706",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.75294118 0.75294118 0.75294118",
    "TextBoldColor": "0.75294118 0.75294118 0.75294118",
    "CursorColor": "0.75294118 0.75294118 0.75294118",
    "SelectionColor": "0.25098039 0.25098039 0.25098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Macintosh"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Macintosh.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
