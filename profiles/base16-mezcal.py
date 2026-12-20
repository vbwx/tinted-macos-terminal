#!/usr/bin/python3
# Mezcal for macOS Terminal
# License: MIT
# Scheme author: Teshre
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
    "ANSIBlackColor": "0.13333333 0.12156863 0.07843137",
    "ANSIRedColor": "0.85490196 0.43137255 0.32941176",
    "ANSIGreenColor": "0.65882353 0.72156863 0.29019608",
    "ANSIYellowColor": "0.85098039 0.64313725 0.25490196",
    "ANSIBlueColor": "0.54117647 0.65098039 0.75294118",
    "ANSIMagentaColor": "0.76078431 0.54117647 0.65882353",
    "ANSICyanColor": "0.43529412 0.78431373 0.68235294",
    "ANSIWhiteColor": "0.91372549 0.88235294 0.81176471",
    "ANSIBrightBlackColor": "0.43137255 0.39215686 0.31372549",
    "ANSIBrightRedColor": "0.85490196 0.43137255 0.32941176",
    "ANSIBrightGreenColor": "0.65882353 0.72156863 0.29019608",
    "ANSIBrightYellowColor": "0.85098039 0.64313725 0.25490196",
    "ANSIBrightBlueColor": "0.54117647 0.65098039 0.75294118",
    "ANSIBrightMagentaColor": "0.76078431 0.54117647 0.65882353",
    "ANSIBrightCyanColor": "0.43529412 0.78431373 0.68235294",
    "ANSIBrightWhiteColor": "0.94901961 0.91764706 0.83921569",
    "BackgroundColor": "0.07450980 0.06666667 0.05490196",
    "TextColor": "0.87843137 0.84705882 0.78431373",
    "TextBoldColor": "0.87843137 0.84705882 0.78431373",
    "CursorColor": "0.87843137 0.84705882 0.78431373",
    "SelectionColor": "0.21176471 0.18823529 0.11764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mezcal"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mezcal.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
