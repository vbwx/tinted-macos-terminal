#!/usr/bin/python3
# Batman for macOS Terminal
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
    "ANSIBlackColor": "0.10588235 0.11372549 0.11764706",
    "ANSIRedColor": "0.90196078 0.85882353 0.26274510",
    "ANSIGreenColor": "0.78431373 0.74509804 0.27450980",
    "ANSIYellowColor": "0.56470588 0.58039216 0.58431373",
    "ANSIBlueColor": "0.45098039 0.43921569 0.45490196",
    "ANSIMagentaColor": "0.45098039 0.44705882 0.44313725",
    "ANSICyanColor": "0.38039216 0.37254902 0.36862745",
    "ANSIWhiteColor": "0.77254902 0.77254902 0.74509804",
    "ANSIBrightBlackColor": "0.42745098 0.43529412 0.43137255",
    "ANSIBrightRedColor": "1.00000000 0.96470588 0.55294118",
    "ANSIBrightGreenColor": "1.00000000 0.94901961 0.48627451",
    "ANSIBrightYellowColor": "0.99607843 0.92941176 0.42352941",
    "ANSIBrightBlueColor": "0.56470588 0.58039216 0.58431373",
    "ANSIBrightMagentaColor": "0.60392157 0.60000000 0.61568627",
    "ANSIBrightCyanColor": "0.63529412 0.63529412 0.64705882",
    "ANSIBrightWhiteColor": "0.85490196 0.85490196 0.83529412",
    "BackgroundColor": "0.10588235 0.11372549 0.11764706",
    "TextColor": "0.65490196 0.65882353 0.63921569",
    "TextBoldColor": "0.65490196 0.65882353 0.63921569",
    "CursorColor": "0.65490196 0.65882353 0.63921569",
    "SelectionColor": "0.31372549 0.32549020 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Batman"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Batman.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
