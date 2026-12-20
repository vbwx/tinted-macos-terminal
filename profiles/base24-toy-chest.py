#!/usr/bin/python3
# Toy Chest for macOS Terminal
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
    "ANSIBlackColor": "0.17254902 0.24705882 0.34117647",
    "ANSIRedColor": "0.74509804 0.17647059 0.14901961",
    "ANSIGreenColor": "0.09803922 0.56862745 0.44313725",
    "ANSIYellowColor": "0.20000000 0.64705882 0.85098039",
    "ANSIBlueColor": "0.19607843 0.36470588 0.58823529",
    "ANSIMagentaColor": "0.54117647 0.36470588 0.85882353",
    "ANSICyanColor": "0.20784314 0.62745098 0.56078431",
    "ANSIWhiteColor": "0.13725490 0.81568627 0.50980392",
    "ANSIBrightBlackColor": "0.18431373 0.50980392 0.53333333",
    "ANSIBrightRedColor": "0.86666667 0.34901961 0.26274510",
    "ANSIBrightGreenColor": "0.18823529 0.81176471 0.48235294",
    "ANSIBrightYellowColor": "0.90588235 0.84313725 0.29411765",
    "ANSIBrightBlueColor": "0.20000000 0.64705882 0.85098039",
    "ANSIBrightMagentaColor": "0.67843137 0.41960784 0.86274510",
    "ANSIBrightCyanColor": "0.25490196 0.76470588 0.67843137",
    "ANSIBrightWhiteColor": "0.83137255 0.83137255 0.83137255",
    "BackgroundColor": "0.13725490 0.21176471 0.29019608",
    "TextColor": "0.15294118 0.71372549 0.51764706",
    "TextBoldColor": "0.15294118 0.71372549 0.51764706",
    "CursorColor": "0.15294118 0.71372549 0.51764706",
    "SelectionColor": "0.19607843 0.40784314 0.53725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Toy Chest"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Toy Chest.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
