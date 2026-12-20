#!/usr/bin/python3
# Night Owlish Light for macOS Terminal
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
    "ANSIBlackColor": "0.89803922 0.90196078 0.90196078",
    "ANSIRedColor": "0.82745098 0.25882353 0.24313725",
    "ANSIGreenColor": "0.16470588 0.63529412 0.59607843",
    "ANSIYellowColor": "0.85490196 0.78431373 0.00392157",
    "ANSIBlueColor": "0.28235294 0.46274510 0.83921569",
    "ANSIMagentaColor": "0.25098039 0.24705882 0.32549020",
    "ANSICyanColor": "0.03137255 0.56862745 0.41568627",
    "ANSIWhiteColor": "0.24705882 0.25490196 0.25490196",
    "ANSIBrightBlackColor": "0.69411765 0.70588235 0.70588235",
    "ANSIBrightRedColor": "0.96862745 0.43137255 0.43137255",
    "ANSIBrightGreenColor": "0.28627451 0.81568627 0.77254902",
    "ANSIBrightYellowColor": "0.85490196 0.76078431 0.41960784",
    "ANSIBrightBlueColor": "0.36078431 0.65490196 0.89411765",
    "ANSIBrightMagentaColor": "0.41176471 0.43921569 0.59607843",
    "ANSIBrightCyanColor": "0.00000000 0.78823529 0.56470588",
    "ANSIBrightWhiteColor": "0.00392157 0.08627451 0.15294118",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.34509804 0.35686275 0.35686275",
    "TextBoldColor": "0.34509804 0.35686275 0.35686275",
    "CursorColor": "0.34509804 0.35686275 0.35686275",
    "SelectionColor": "0.79607843 0.80392157 0.80392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Night Owlish Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Night Owlish Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
