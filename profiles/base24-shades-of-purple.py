#!/usr/bin/python3
# Shades Of Purple for macOS Terminal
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
    "ANSIRedColor": "0.85098039 0.01568627 0.16078431",
    "ANSIGreenColor": "0.22745098 0.85098039 0.00000000",
    "ANSIYellowColor": "0.40784314 0.44313725 1.00000000",
    "ANSIBlueColor": "0.41176471 0.26274510 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.16862745 0.43921569",
    "ANSICyanColor": "0.00000000 0.77254902 0.78039216",
    "ANSIWhiteColor": "0.78039216 0.78039216 0.78039216",
    "ANSIBrightBlackColor": "0.49803922 0.49803922 0.49803922",
    "ANSIBrightRedColor": "0.97647059 0.16078431 0.10588235",
    "ANSIBrightGreenColor": "0.25882353 0.83137255 0.14509804",
    "ANSIBrightYellowColor": "0.94509804 0.81568627 0.00000000",
    "ANSIBrightBlueColor": "0.40784314 0.44313725 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.46274510 1.00000000",
    "ANSIBrightCyanColor": "0.47450980 0.90588235 0.98039216",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.11764706 0.11372549 0.25098039",
    "TextColor": "0.68627451 0.68627451 0.68627451",
    "TextBoldColor": "0.68627451 0.68627451 0.68627451",
    "CursorColor": "0.68627451 0.68627451 0.68627451",
    "SelectionColor": "0.40392157 0.40392157 0.40392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Shades Of Purple"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Shades Of Purple.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
