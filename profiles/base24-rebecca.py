#!/usr/bin/python3
# Rebecca for macOS Terminal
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
    "ANSIBlackColor": "0.07058824 0.07450980 0.11372549",
    "ANSIRedColor": "0.86666667 0.46274510 0.33333333",
    "ANSIGreenColor": "0.01568627 0.85882353 0.70588235",
    "ANSIYellowColor": "0.41176471 0.74901961 0.98039216",
    "ANSIBlueColor": "0.47843137 0.64705882 1.00000000",
    "ANSIMagentaColor": "0.74509804 0.60784314 0.97254902",
    "ANSICyanColor": "0.33725490 0.82745098 0.75686275",
    "ANSIWhiteColor": "0.89019608 0.88627451 0.90980392",
    "ANSIBrightBlackColor": "0.52156863 0.52156863 0.67450980",
    "ANSIBrightRedColor": "1.00000000 0.56862745 0.80392157",
    "ANSIBrightGreenColor": "0.00000000 0.91372549 0.75294118",
    "ANSIBrightYellowColor": "0.99607843 0.98823529 0.65882353",
    "ANSIBrightBlueColor": "0.41176471 0.74901961 0.98039216",
    "ANSIBrightMagentaColor": "0.75294118 0.49803922 0.97254902",
    "ANSIBrightCyanColor": "0.54509804 0.98823529 0.88235294",
    "ANSIBrightWhiteColor": "0.95294118 0.94901961 0.97254902",
    "BackgroundColor": "0.16078431 0.16470588 0.26666667",
    "TextColor": "0.76470588 0.76470588 0.83137255",
    "TextBoldColor": "0.76470588 0.76470588 0.83137255",
    "CursorColor": "0.76470588 0.76470588 0.83137255",
    "SelectionColor": "0.40000000 0.40000000 0.60000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Rebecca"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Rebecca.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
