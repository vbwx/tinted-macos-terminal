#!/usr/bin/python3
# Square for macOS Terminal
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
    "ANSIBlackColor": "0.01960784 0.01960784 0.01960784",
    "ANSIRedColor": "0.91372549 0.53725490 0.48627451",
    "ANSIGreenColor": "0.71372549 0.21568627 0.49019608",
    "ANSIYellowColor": "0.71372549 0.87058824 0.98431373",
    "ANSIBlueColor": "0.66274510 0.80392157 0.92156863",
    "ANSIMagentaColor": "0.45882353 0.31372549 0.48235294",
    "ANSICyanColor": "0.78823529 0.79215686 0.92549020",
    "ANSIWhiteColor": "0.94901961 0.94901961 0.94901961",
    "ANSIBrightBlackColor": "0.29411765 0.29411765 0.29411765",
    "ANSIBrightRedColor": "0.97647059 0.57254902 0.52549020",
    "ANSIBrightGreenColor": "0.76470588 0.96862745 0.52549020",
    "ANSIBrightYellowColor": "0.98823529 0.98431373 0.80000000",
    "ANSIBrightBlueColor": "0.71372549 0.87058824 0.98431373",
    "ANSIBrightMagentaColor": "0.67843137 0.49803922 0.65882353",
    "ANSIBrightCyanColor": "0.84313725 0.85098039 0.98823529",
    "ANSIBrightWhiteColor": "0.88627451 0.88627451 0.88627451",
    "BackgroundColor": "0.10196078 0.10196078 0.10196078",
    "TextColor": "0.72941176 0.72941176 0.72941176",
    "TextBoldColor": "0.72941176 0.72941176 0.72941176",
    "CursorColor": "0.72941176 0.72941176 0.72941176",
    "SelectionColor": "0.07843137 0.07843137 0.07843137"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Square"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Square.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
