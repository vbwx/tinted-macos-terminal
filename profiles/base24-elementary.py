#!/usr/bin/python3
# Elementary for macOS Terminal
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
    "ANSIBlackColor": "0.14117647 0.14117647 0.14117647",
    "ANSIRedColor": "0.83921569 0.10588235 0.08235294",
    "ANSIGreenColor": "0.34901961 0.64313725 0.07450980",
    "ANSIYellowColor": "0.03137255 0.33333333 0.99607843",
    "ANSIBlueColor": "0.01960784 0.22745098 0.54901961",
    "ANSIMagentaColor": "0.89411765 0.00000000 0.21960784",
    "ANSICyanColor": "0.14509804 0.58039216 0.87843137",
    "ANSIWhiteColor": "0.93333333 0.93333333 0.93333333",
    "ANSIBrightBlackColor": "0.45098039 0.45098039 0.45098039",
    "ANSIBrightRedColor": "0.98431373 0.10588235 0.09411765",
    "ANSIBrightGreenColor": "0.41568627 0.75686275 0.09411765",
    "ANSIBrightYellowColor": "0.99215686 0.78039216 0.05490196",
    "ANSIBrightBlueColor": "0.03137255 0.33333333 0.99607843",
    "ANSIBrightMagentaColor": "0.98431373 0.00000000 0.30980392",
    "ANSIBrightCyanColor": "0.24313725 0.65490196 0.98823529",
    "ANSIBrightWhiteColor": "0.93333333 0.93333333 0.93333333",
    "BackgroundColor": "0.09411765 0.09411765 0.09411765",
    "TextColor": "0.77254902 0.77254902 0.77254902",
    "TextBoldColor": "0.77254902 0.77254902 0.77254902",
    "CursorColor": "0.77254902 0.77254902 0.77254902",
    "SelectionColor": "0.29019608 0.29019608 0.29019608"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Elementary"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Elementary.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
