#!/usr/bin/python3
# Front End Delight for macOS Terminal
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
    "ANSIBlackColor": "0.14117647 0.14117647 0.14901961",
    "ANSIRedColor": "0.97254902 0.31372549 0.10196078",
    "ANSIGreenColor": "0.33725490 0.34117647 0.27450980",
    "ANSIYellowColor": "0.20000000 0.57647059 0.78823529",
    "ANSIBlueColor": "0.17254902 0.43921569 0.71764706",
    "ANSIMagentaColor": "0.94117647 0.17647059 0.30588235",
    "ANSICyanColor": "0.23137255 0.62745098 0.64705882",
    "ANSIWhiteColor": "0.67450980 0.67450980 0.67450980",
    "ANSIBrightBlackColor": "0.44313725 0.67450980 0.48627451",
    "ANSIBrightRedColor": "0.96470588 0.26274510 0.09803922",
    "ANSIBrightGreenColor": "0.45490196 0.92156863 0.29803922",
    "ANSIBrightYellowColor": "0.98823529 0.76078431 0.14117647",
    "ANSIBrightBlueColor": "0.20000000 0.57647059 0.78823529",
    "ANSIBrightMagentaColor": "0.90588235 0.36862745 0.30588235",
    "ANSIBrightCyanColor": "0.30588235 0.73725490 0.89803922",
    "ANSIBrightWhiteColor": "0.67450980 0.67450980 0.67450980",
    "BackgroundColor": "0.10588235 0.10588235 0.11372549",
    "TextColor": "0.59607843 0.67450980 0.61176471",
    "TextBoldColor": "0.59607843 0.67450980 0.61176471",
    "CursorColor": "0.59607843 0.67450980 0.61176471",
    "SelectionColor": "0.36862745 0.67450980 0.42352941"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Front End Delight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Front End Delight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
