#!/usr/bin/python3
# Lovelace for macOS Terminal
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
    "ANSIBlackColor": "0.15686275 0.16470588 0.21176471",
    "ANSIRedColor": "0.95294118 0.49803922 0.59215686",
    "ANSIGreenColor": "0.35294118 0.87058824 0.80392157",
    "ANSIYellowColor": "0.33333333 0.43529412 1.00000000",
    "ANSIBlueColor": "0.53333333 0.59215686 0.95686275",
    "ANSIMagentaColor": "0.77254902 0.45490196 0.86666667",
    "ANSICyanColor": "0.47450980 0.90196078 0.95294118",
    "ANSIWhiteColor": "0.99215686 0.99215686 0.99215686",
    "ANSIBrightBlackColor": "0.43921569 0.44705882 0.50588235",
    "ANSIBrightRedColor": "1.00000000 0.28627451 0.44313725",
    "ANSIBrightGreenColor": "0.09411765 0.89019608 0.78431373",
    "ANSIBrightYellowColor": "1.00000000 0.50196078 0.21568627",
    "ANSIBrightBlueColor": "0.33333333 0.43529412 1.00000000",
    "ANSIBrightMagentaColor": "0.69019608 0.26274510 0.81960784",
    "ANSIBrightCyanColor": "0.24705882 0.86274510 0.93333333",
    "ANSIBrightWhiteColor": "0.74509804 0.74509804 0.75686275",
    "BackgroundColor": "0.11372549 0.12156863 0.15686275",
    "TextColor": "0.80784314 0.80784314 0.82745098",
    "TextBoldColor": "0.80784314 0.80784314 0.82745098",
    "CursorColor": "0.80784314 0.80784314 0.82745098",
    "SelectionColor": "0.25490196 0.26666667 0.34509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lovelace"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lovelace.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
