#!/usr/bin/python3
# Molokai for macOS Terminal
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
    "ANSIBlackColor": "0.07058824 0.07058824 0.07058824",
    "ANSIRedColor": "0.98039216 0.14509804 0.45098039",
    "ANSIGreenColor": "0.59215686 0.88235294 0.13725490",
    "ANSIYellowColor": "0.00000000 0.68627451 1.00000000",
    "ANSIBlueColor": "0.05882353 0.49803922 0.81176471",
    "ANSIMagentaColor": "0.52941176 0.00000000 1.00000000",
    "ANSICyanColor": "0.25882353 0.65490196 0.81176471",
    "ANSIWhiteColor": "0.73333333 0.73333333 0.73333333",
    "ANSIBrightBlackColor": "0.43137255 0.43137255 0.43137255",
    "ANSIBrightRedColor": "0.96078431 0.40000000 0.61176471",
    "ANSIBrightGreenColor": "0.69019608 0.87843137 0.36862745",
    "ANSIBrightYellowColor": "0.99607843 0.94901961 0.42352941",
    "ANSIBrightBlueColor": "0.00000000 0.68627451 1.00000000",
    "ANSIBrightMagentaColor": "0.68627451 0.52941176 1.00000000",
    "ANSIBrightCyanColor": "0.31372549 0.80392157 0.99607843",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.07058824 0.07058824 0.07058824",
    "TextColor": "0.63137255 0.63137255 0.63137255",
    "TextBoldColor": "0.63137255 0.63137255 0.63137255",
    "CursorColor": "0.63137255 0.63137255 0.63137255",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Molokai"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Molokai.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
