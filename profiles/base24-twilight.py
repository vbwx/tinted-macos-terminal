#!/usr/bin/python3
# Twilight for macOS Terminal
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
    "ANSIBlackColor": "0.07843137 0.07843137 0.07843137",
    "ANSIRedColor": "0.75294118 0.42352941 0.26274510",
    "ANSIGreenColor": "0.68627451 0.72549020 0.47450980",
    "ANSIYellowColor": "0.35294118 0.36470588 0.38039216",
    "ANSIBlueColor": "0.26666667 0.27450980 0.28627451",
    "ANSIMagentaColor": "0.70588235 0.74509804 0.48235294",
    "ANSICyanColor": "0.46666667 0.50980392 0.51764706",
    "ANSIWhiteColor": "0.99607843 1.00000000 0.82745098",
    "ANSIBrightBlackColor": "0.36078431 0.36078431 0.31764706",
    "ANSIBrightRedColor": "0.86666667 0.48627451 0.29803922",
    "ANSIBrightGreenColor": "0.79607843 0.84705882 0.54901961",
    "ANSIBrightYellowColor": "0.88235294 0.76862745 0.49019608",
    "ANSIBrightBlueColor": "0.35294118 0.36470588 0.38039216",
    "ANSIBrightMagentaColor": "0.81568627 0.85882353 0.55686275",
    "ANSIBrightCyanColor": "0.54117647 0.59607843 0.60392157",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 0.82745098",
    "BackgroundColor": "0.07843137 0.07843137 0.07843137",
    "TextColor": "0.78431373 0.78431373 0.65490196",
    "TextBoldColor": "0.78431373 0.78431373 0.65490196",
    "CursorColor": "0.78431373 0.78431373 0.65490196",
    "SelectionColor": "0.14901961 0.14901961 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Twilight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Twilight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
