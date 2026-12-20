#!/usr/bin/python3
# Argonaut for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.13333333 0.13333333 0.13333333",
    "ANSIRedColor": "1.00000000 0.00000000 0.05882353",
    "ANSIGreenColor": "0.54901961 0.87843137 0.03921569",
    "ANSIYellowColor": "0.00000000 0.57254902 1.00000000",
    "ANSIBlueColor": "0.00000000 0.55294118 0.97254902",
    "ANSIMagentaColor": "0.42352941 0.26274510 0.64705882",
    "ANSICyanColor": "0.00000000 0.84313725 0.92156863",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.44705882 0.44705882 0.44705882",
    "ANSIBrightRedColor": "1.00000000 0.15294118 0.24705882",
    "ANSIBrightGreenColor": "0.67058824 0.87843137 0.35294118",
    "ANSIBrightYellowColor": "1.00000000 0.81960784 0.25490196",
    "ANSIBrightBlueColor": "0.00000000 0.57254902 1.00000000",
    "ANSIBrightMagentaColor": "0.60392157 0.37254902 0.92156863",
    "ANSIBrightCyanColor": "0.40392157 1.00000000 0.93725490",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.05098039 0.05882353 0.09411765",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.26666667 0.26666667 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Argonaut"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Argonaut.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
