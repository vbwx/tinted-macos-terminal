#!/usr/bin/python3
# Shapeshifter for macOS Terminal
# License: MIT
# Scheme author: Tyler Benziger (http://tybenz.com)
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
    "ANSIBlackColor": "0.87843137 0.87843137 0.87843137",
    "ANSIRedColor": "0.91372549 0.18431373 0.18431373",
    "ANSIGreenColor": "0.05490196 0.84705882 0.22352941",
    "ANSIYellowColor": "0.86666667 0.86666667 0.07450980",
    "ANSIBlueColor": "0.23137255 0.28235294 0.89019608",
    "ANSIMagentaColor": "0.97647059 0.58823529 0.88627451",
    "ANSICyanColor": "0.13725490 0.92941176 0.85490196",
    "ANSIWhiteColor": "0.01568627 0.01568627 0.01568627",
    "ANSIBrightBlackColor": "0.33333333 0.33333333 0.33333333",
    "ANSIBrightRedColor": "0.91372549 0.18431373 0.18431373",
    "ANSIBrightGreenColor": "0.05490196 0.84705882 0.22352941",
    "ANSIBrightYellowColor": "0.86666667 0.86666667 0.07450980",
    "ANSIBrightBlueColor": "0.23137255 0.28235294 0.89019608",
    "ANSIBrightMagentaColor": "0.97647059 0.58823529 0.88627451",
    "ANSIBrightCyanColor": "0.13725490 0.92941176 0.85490196",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.97647059 0.97647059 0.97647059",
    "TextColor": "0.06274510 0.12549020 0.08235294",
    "TextBoldColor": "0.06274510 0.12549020 0.08235294",
    "CursorColor": "0.06274510 0.12549020 0.08235294",
    "SelectionColor": "0.67058824 0.67058824 0.67058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Shapeshifter"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Shapeshifter.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
