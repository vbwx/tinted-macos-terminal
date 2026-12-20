#!/usr/bin/python3
# Cobalt2 for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.21568627 0.86666667 0.12941176",
    "ANSIYellowColor": "0.33333333 0.33333333 1.00000000",
    "ANSIBlueColor": "0.07843137 0.37647059 0.82352941",
    "ANSIMagentaColor": "1.00000000 0.00000000 0.36470588",
    "ANSICyanColor": "0.00000000 0.73333333 0.73333333",
    "ANSIWhiteColor": "0.73333333 0.73333333 0.73333333",
    "ANSIBrightBlackColor": "0.43137255 0.43137255 0.43137255",
    "ANSIBrightRedColor": "0.95686275 0.05098039 0.09019608",
    "ANSIBrightGreenColor": "0.23137255 0.81176471 0.11372549",
    "ANSIBrightYellowColor": "0.92549020 0.78431373 0.03529412",
    "ANSIBrightBlueColor": "0.33333333 0.33333333 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.33333333 1.00000000",
    "ANSIBrightCyanColor": "0.41568627 0.89019608 0.97647059",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.07058824 0.14901961 0.21568627",
    "TextColor": "0.63137255 0.63137255 0.63137255",
    "TextBoldColor": "0.63137255 0.63137255 0.63137255",
    "CursorColor": "0.63137255 0.63137255 0.63137255",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cobalt2"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cobalt2.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
