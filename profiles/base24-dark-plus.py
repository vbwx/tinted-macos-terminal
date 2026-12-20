#!/usr/bin/python3
# Dark Plus for macOS Terminal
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
    "ANSIRedColor": "0.80392157 0.19215686 0.19215686",
    "ANSIGreenColor": "0.05098039 0.73725490 0.47450980",
    "ANSIYellowColor": "0.23137255 0.55686275 0.91764706",
    "ANSIBlueColor": "0.14117647 0.44705882 0.78431373",
    "ANSIMagentaColor": "0.73725490 0.24705882 0.73725490",
    "ANSICyanColor": "0.06666667 0.65882353 0.80392157",
    "ANSIWhiteColor": "0.89803922 0.89803922 0.89803922",
    "ANSIBrightBlackColor": "0.52156863 0.52156863 0.52156863",
    "ANSIBrightRedColor": "0.94509804 0.29803922 0.29803922",
    "ANSIBrightGreenColor": "0.13725490 0.81960784 0.54509804",
    "ANSIBrightYellowColor": "0.96078431 0.96078431 0.26274510",
    "ANSIBrightBlueColor": "0.23137255 0.55686275 0.91764706",
    "ANSIBrightMagentaColor": "0.83921569 0.43921569 0.83921569",
    "ANSIBrightCyanColor": "0.16078431 0.72156863 0.85882353",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.89803922",
    "BackgroundColor": "0.05490196 0.05490196 0.05490196",
    "TextColor": "0.77254902 0.77254902 0.77254902",
    "TextBoldColor": "0.77254902 0.77254902 0.77254902",
    "CursorColor": "0.77254902 0.77254902 0.77254902",
    "SelectionColor": "0.40000000 0.40000000 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Dark Plus"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Dark Plus.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
