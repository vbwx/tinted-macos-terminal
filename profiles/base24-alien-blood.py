#!/usr/bin/python3
# Alien Blood for macOS Terminal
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
    "ANSIBlackColor": "0.06666667 0.14901961 0.08235294",
    "ANSIRedColor": "0.49803922 0.16862745 0.14901961",
    "ANSIGreenColor": "0.18431373 0.49411765 0.14509804",
    "ANSIYellowColor": "0.00000000 0.66274510 0.87450980",
    "ANSIBlueColor": "0.18431373 0.41176471 0.49803922",
    "ANSIMagentaColor": "0.27843137 0.34117647 0.49411765",
    "ANSICyanColor": "0.19215686 0.49803922 0.46274510",
    "ANSIWhiteColor": "0.39215686 0.49019608 0.45882353",
    "ANSIBrightBlackColor": "0.27450980 0.32941176 0.16470588",
    "ANSIBrightRedColor": "0.87450980 0.50196078 0.03137255",
    "ANSIBrightGreenColor": "0.09411765 0.87843137 0.00000000",
    "ANSIBrightYellowColor": "0.74117647 0.87843137 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.66274510 0.87450980",
    "ANSIBrightMagentaColor": "0.00000000 0.34509804 0.87450980",
    "ANSIBrightCyanColor": "0.00000000 0.87450980 0.76470588",
    "ANSIBrightWhiteColor": "0.45098039 0.97647059 0.56470588",
    "BackgroundColor": "0.05882353 0.08627451 0.05882353",
    "TextColor": "0.35294118 0.43529412 0.36078431",
    "TextBoldColor": "0.35294118 0.43529412 0.36078431",
    "CursorColor": "0.35294118 0.43529412 0.36078431",
    "SelectionColor": "0.23529412 0.27843137 0.06666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Alien Blood"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Alien Blood.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
