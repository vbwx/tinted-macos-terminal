#!/usr/bin/python3
# Operator Mono Dark for macOS Terminal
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
    "ANSIBlackColor": "0.35294118 0.35294118 0.35294118",
    "ANSIRedColor": "0.79215686 0.21568627 0.17647059",
    "ANSIGreenColor": "0.30196078 0.48235294 0.22745098",
    "ANSIYellowColor": "0.53725490 0.82745098 0.96470588",
    "ANSIBlueColor": "0.26274510 0.52941176 0.81176471",
    "ANSIMagentaColor": "0.72156863 0.42352941 0.70588235",
    "ANSICyanColor": "0.44705882 0.83137255 0.77647059",
    "ANSIWhiteColor": "0.80392157 0.82745098 0.80392157",
    "ANSIBrightBlackColor": "0.65098039 0.65882353 0.65098039",
    "ANSIBrightRedColor": "0.76470588 0.49019608 0.38431373",
    "ANSIBrightGreenColor": "0.51372549 0.81568627 0.63529412",
    "ANSIBrightYellowColor": "0.99215686 0.99215686 0.77254902",
    "ANSIBrightBlueColor": "0.53725490 0.82745098 0.96470588",
    "ANSIBrightMagentaColor": "0.99607843 0.17254902 0.47450980",
    "ANSIBrightCyanColor": "0.50980392 0.91372549 0.85490196",
    "ANSIBrightWhiteColor": "0.99215686 0.99215686 0.96470588",
    "BackgroundColor": "0.09803922 0.09803922 0.09803922",
    "TextColor": "0.75294118 0.76862745 0.75294118",
    "TextBoldColor": "0.75294118 0.76862745 0.75294118",
    "CursorColor": "0.75294118 0.76862745 0.75294118",
    "SelectionColor": "0.60392157 0.60392157 0.60000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Operator Mono Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Operator Mono Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
