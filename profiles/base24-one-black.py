#!/usr/bin/python3
# One Black for macOS Terminal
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
    "ANSIRedColor": "0.87843137 0.33333333 0.38039216",
    "ANSIGreenColor": "0.54901961 0.76078431 0.39607843",
    "ANSIYellowColor": "0.90196078 0.72549020 0.39607843",
    "ANSIBlueColor": "0.29019608 0.64705882 0.94117647",
    "ANSIMagentaColor": "0.75686275 0.38431373 0.87058824",
    "ANSICyanColor": "0.25882353 0.70196078 0.76078431",
    "ANSIWhiteColor": "0.90196078 0.90196078 0.90196078",
    "ANSIBrightBlackColor": "0.32941176 0.34509804 0.38431373",
    "ANSIBrightRedColor": "1.00000000 0.38039216 0.43137255",
    "ANSIBrightGreenColor": "0.64705882 0.87843137 0.45882353",
    "ANSIBrightYellowColor": "0.94117647 0.64313725 0.36470588",
    "ANSIBrightBlueColor": "0.30196078 0.76862745 1.00000000",
    "ANSIBrightMagentaColor": "0.87058824 0.45098039 1.00000000",
    "ANSIBrightCyanColor": "0.29803922 0.81960784 0.87843137",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.67058824 0.69803922 0.74901961",
    "TextBoldColor": "0.67058824 0.69803922 0.74901961",
    "CursorColor": "0.67058824 0.69803922 0.74901961",
    "SelectionColor": "0.30980392 0.33725490 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "One Black"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "One Black.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
