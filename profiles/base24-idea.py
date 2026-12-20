#!/usr/bin/python3
# Idea for macOS Terminal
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
    "ANSIBlackColor": "0.67450980 0.67450980 0.67450980",
    "ANSIRedColor": "0.98431373 0.32156863 0.33333333",
    "ANSIGreenColor": "0.59607843 0.71372549 0.10588235",
    "ANSIYellowColor": "0.42352941 0.60784314 0.92941176",
    "ANSIBlueColor": "0.26274510 0.49411765 0.90196078",
    "ANSIMagentaColor": "0.61568627 0.45098039 0.69019608",
    "ANSICyanColor": "0.14117647 0.53333333 0.52549020",
    "ANSIWhiteColor": "0.09019608 0.09019608 0.09019608",
    "ANSIBrightBlackColor": "0.77254902 0.77254902 0.77254902",
    "ANSIBrightRedColor": "0.98823529 0.43529412 0.44705882",
    "ANSIBrightGreenColor": "0.59607843 0.71372549 0.10588235",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.03921569",
    "ANSIBrightBlueColor": "0.42352941 0.60784314 0.92941176",
    "ANSIBrightMagentaColor": "0.98823529 0.49411765 0.99607843",
    "ANSIBrightCyanColor": "0.14117647 0.53333333 0.52549020",
    "ANSIBrightWhiteColor": "0.09019608 0.09019608 0.09019608",
    "BackgroundColor": "0.12549020 0.12549020 0.12549020",
    "TextColor": "0.31764706 0.31764706 0.31764706",
    "TextBoldColor": "0.31764706 0.31764706 0.31764706",
    "CursorColor": "0.31764706 0.31764706 0.31764706",
    "SelectionColor": "1.00000000 0.99607843 0.99607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Idea"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Idea.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
