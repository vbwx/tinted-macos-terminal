#!/usr/bin/python3
# Ollie for macOS Terminal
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
    "ANSIRedColor": "0.67058824 0.18039216 0.18823529",
    "ANSIGreenColor": "0.19215686 0.67058824 0.37647059",
    "ANSIYellowColor": "0.26666667 0.52941176 1.00000000",
    "ANSIBlueColor": "0.17254902 0.33725490 0.67058824",
    "ANSIMagentaColor": "0.68627451 0.51764706 0.15294118",
    "ANSICyanColor": "0.12156863 0.64705882 0.67058824",
    "ANSIWhiteColor": "0.54117647 0.55294118 0.67058824",
    "ANSIBrightBlackColor": "0.40000000 0.29411765 0.27450980",
    "ANSIBrightRedColor": "1.00000000 0.23921569 0.28235294",
    "ANSIBrightGreenColor": "0.23137255 1.00000000 0.60000000",
    "ANSIBrightYellowColor": "1.00000000 0.36862745 0.11764706",
    "ANSIBrightBlueColor": "0.26666667 0.52941176 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.76078431 0.10980392",
    "ANSIBrightCyanColor": "0.11764706 0.98039216 1.00000000",
    "ANSIBrightWhiteColor": "0.35686275 0.42745098 0.65490196",
    "BackgroundColor": "0.12941176 0.12549020 0.14117647",
    "TextColor": "0.49411765 0.46666667 0.53725490",
    "TextBoldColor": "0.49411765 0.46666667 0.53725490",
    "CursorColor": "0.49411765 0.46666667 0.53725490",
    "SelectionColor": "0.35294118 0.21176471 0.14509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ollie"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ollie.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
