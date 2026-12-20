#!/usr/bin/python3
# IR Black for macOS Terminal
# License: MIT
# Scheme author: Timothée Poisot (http://timotheepoisot.fr)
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
    "ANSIBlackColor": "0.14117647 0.14117647 0.13333333",
    "ANSIRedColor": "1.00000000 0.42352941 0.37647059",
    "ANSIGreenColor": "0.65882353 1.00000000 0.37647059",
    "ANSIYellowColor": "1.00000000 1.00000000 0.71372549",
    "ANSIBlueColor": "0.58823529 0.79607843 0.99607843",
    "ANSIMagentaColor": "1.00000000 0.45098039 0.99215686",
    "ANSICyanColor": "0.77647059 0.77254902 0.99607843",
    "ANSIWhiteColor": "0.85098039 0.84313725 0.80000000",
    "ANSIBrightBlackColor": "0.42352941 0.42352941 0.40000000",
    "ANSIBrightRedColor": "1.00000000 0.42352941 0.37647059",
    "ANSIBrightGreenColor": "0.65882353 1.00000000 0.37647059",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.71372549",
    "ANSIBrightBlueColor": "0.58823529 0.79607843 0.99607843",
    "ANSIBrightMagentaColor": "1.00000000 0.45098039 0.99215686",
    "ANSIBrightCyanColor": "0.77647059 0.77254902 0.99607843",
    "ANSIBrightWhiteColor": "0.99215686 0.98431373 0.93333333",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.70980392 0.70196078 0.66666667",
    "TextBoldColor": "0.70980392 0.70196078 0.66666667",
    "CursorColor": "0.70980392 0.70196078 0.66666667",
    "SelectionColor": "0.28235294 0.28235294 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "IR Black"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "IR Black.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
