#!/usr/bin/python3
# Sleepy Hollow for macOS Terminal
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
    "ANSIBlackColor": "0.34117647 0.12549020 0.00000000",
    "ANSIRedColor": "0.72549020 0.22352941 0.20392157",
    "ANSIGreenColor": "0.56470588 0.46666667 0.24313725",
    "ANSIYellowColor": "0.50196078 0.52156863 0.93725490",
    "ANSIBlueColor": "0.36862745 0.38431373 0.70588235",
    "ANSIMagentaColor": "0.62745098 0.48627451 0.48235294",
    "ANSICyanColor": "0.55686275 0.68235294 0.66274510",
    "ANSIWhiteColor": "0.68627451 0.60392157 0.56862745",
    "ANSIBrightBlackColor": "0.40000000 0.36862745 0.42352941",
    "ANSIBrightRedColor": "0.85098039 0.26666667 0.24313725",
    "ANSIBrightGreenColor": "0.83921569 0.69019608 0.30588235",
    "ANSIBrightYellowColor": "0.96470588 0.40392157 0.07450980",
    "ANSIBrightBlueColor": "0.50196078 0.52156863 0.93725490",
    "ANSIBrightMagentaColor": "0.88235294 0.76078431 0.72941176",
    "ANSIBrightCyanColor": "0.64313725 0.85882353 0.90588235",
    "ANSIBrightWhiteColor": "0.81960784 0.78039216 0.66274510",
    "BackgroundColor": "0.07058824 0.07058824 0.07450980",
    "TextColor": "0.58823529 0.52549020 0.51764706",
    "TextBoldColor": "0.58823529 0.52549020 0.51764706",
    "CursorColor": "0.58823529 0.52549020 0.51764706",
    "SelectionColor": "0.30588235 0.29411765 0.37647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sleepy Hollow"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sleepy Hollow.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
