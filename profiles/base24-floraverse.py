#!/usr/bin/python3
# Floraverse for macOS Terminal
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
    "ANSIBlackColor": "0.03137255 0.00000000 0.18039216",
    "ANSIRedColor": "0.39215686 0.00000000 0.17254902",
    "ANSIGreenColor": "0.36470588 0.45098039 0.10196078",
    "ANSIYellowColor": "0.25098039 0.64313725 0.81176471",
    "ANSIBlueColor": "0.11372549 0.42745098 0.63137255",
    "ANSIMagentaColor": "0.71764706 0.02745098 0.49411765",
    "ANSICyanColor": "0.25882353 0.63921569 0.54901961",
    "ANSIWhiteColor": "0.95294118 0.87843137 0.72156863",
    "ANSIBrightBlackColor": "0.38823529 0.30588235 0.40392157",
    "ANSIBrightRedColor": "0.81568627 0.12549020 0.38823529",
    "ANSIBrightGreenColor": "0.70588235 0.80784314 0.34901961",
    "ANSIBrightYellowColor": "0.98039216 0.76470588 0.34117647",
    "ANSIBrightBlueColor": "0.25098039 0.64313725 0.81176471",
    "ANSIBrightMagentaColor": "0.94509804 0.16470588 0.68235294",
    "ANSIBrightCyanColor": "0.38431373 0.79215686 0.65882353",
    "ANSIBrightWhiteColor": "1.00000000 0.96078431 0.85882353",
    "BackgroundColor": "0.05490196 0.04705882 0.08235294",
    "TextColor": "0.76470588 0.68627451 0.61568627",
    "TextBoldColor": "0.76470588 0.68627451 0.61568627",
    "CursorColor": "0.76470588 0.68627451 0.61568627",
    "SelectionColor": "0.20000000 0.11764706 0.30196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Floraverse"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Floraverse.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
