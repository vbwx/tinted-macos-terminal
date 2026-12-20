#!/usr/bin/python3
# Vesper for macOS Terminal
# License: MIT
# Scheme author: FormalSnake (https://github.com/formalsnake)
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
    "ANSIBlackColor": "0.13725490 0.13725490 0.13725490",
    "ANSIRedColor": "0.87058824 0.43137255 0.43137255",
    "ANSIGreenColor": "0.37254902 0.52941176 0.52941176",
    "ANSIYellowColor": "1.00000000 0.78039216 0.60000000",
    "ANSIBlueColor": "0.55686275 0.66666667 0.66666667",
    "ANSIMagentaColor": "0.83921569 0.56470588 0.58039216",
    "ANSICyanColor": "0.37647059 0.64705882 0.57254902",
    "ANSIWhiteColor": "0.75686275 0.75686275 0.75686275",
    "ANSIBrightBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIBrightRedColor": "0.87058824 0.43137255 0.43137255",
    "ANSIBrightGreenColor": "0.37254902 0.52941176 0.52941176",
    "ANSIBrightYellowColor": "1.00000000 0.78039216 0.60000000",
    "ANSIBrightBlueColor": "0.55686275 0.66666667 0.66666667",
    "ANSIBrightMagentaColor": "0.83921569 0.56470588 0.58039216",
    "ANSIBrightCyanColor": "0.37647059 0.64705882 0.57254902",
    "ANSIBrightWhiteColor": "0.83529412 0.83529412 0.83529412",
    "BackgroundColor": "0.06274510 0.06274510 0.06274510",
    "TextColor": "0.71764706 0.71764706 0.71764706",
    "TextBoldColor": "0.71764706 0.71764706 0.71764706",
    "CursorColor": "0.71764706 0.71764706 0.71764706",
    "SelectionColor": "0.13333333 0.13333333 0.13333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Vesper"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Vesper.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
