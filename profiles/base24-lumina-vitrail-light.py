#!/usr/bin/python3
# Lumina Vitrail Light for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.96470588 0.95294118 0.92156863",
    "ANSIRedColor": "0.45882353 0.13333333 0.00000000",
    "ANSIGreenColor": "0.00000000 0.28627451 0.05882353",
    "ANSIYellowColor": "0.48627451 0.27843137 0.00000000",
    "ANSIBlueColor": "0.09019608 0.16078431 0.69803922",
    "ANSIMagentaColor": "0.28627451 0.19215686 0.55686275",
    "ANSICyanColor": "0.00000000 0.35686275 0.44705882",
    "ANSIWhiteColor": "0.29019608 0.28235294 0.25490196",
    "ANSIBrightBlackColor": "0.85490196 0.84313725 0.81176471",
    "ANSIBrightRedColor": "0.34509804 0.09019608 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.20392157 0.03137255",
    "ANSIBrightYellowColor": "0.38431373 0.21568627 0.00000000",
    "ANSIBrightBlueColor": "0.07058824 0.14117647 0.48235294",
    "ANSIBrightMagentaColor": "0.28235294 0.05098039 0.36862745",
    "ANSIBrightCyanColor": "0.00000000 0.27450980 0.34901961",
    "ANSIBrightWhiteColor": "0.05882353 0.07843137 0.11372549",
    "BackgroundColor": "0.98823529 0.98039216 0.95686275",
    "TextColor": "0.05882353 0.07843137 0.11372549",
    "TextBoldColor": "0.05882353 0.07843137 0.11372549",
    "CursorColor": "0.05882353 0.07843137 0.11372549",
    "SelectionColor": "0.91764706 0.90980392 0.87450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Vitrail Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Vitrail Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
