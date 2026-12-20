#!/usr/bin/python3
# Lumina Quartz Light for macOS Terminal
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
    "ANSIBlackColor": "0.93333333 0.94117647 0.96078431",
    "ANSIRedColor": "0.49019608 0.16862745 0.15686275",
    "ANSIGreenColor": "0.12941176 0.45882353 0.31372549",
    "ANSIYellowColor": "0.60392157 0.39215686 0.17254902",
    "ANSIBlueColor": "0.26666667 0.40784314 0.58039216",
    "ANSIMagentaColor": "0.46274510 0.32549020 0.64705882",
    "ANSICyanColor": "0.00000000 0.43921569 0.57254902",
    "ANSIWhiteColor": "0.27450980 0.28235294 0.29411765",
    "ANSIBrightBlackColor": "0.82352941 0.83137255 0.85098039",
    "ANSIBrightRedColor": "0.35294118 0.14509804 0.13333333",
    "ANSIBrightGreenColor": "0.12941176 0.36862745 0.25490196",
    "ANSIBrightYellowColor": "0.50980392 0.31764706 0.10980392",
    "ANSIBrightBlueColor": "0.19215686 0.32941176 0.49411765",
    "ANSIBrightMagentaColor": "0.42352941 0.24705882 0.41176471",
    "ANSIBrightCyanColor": "0.06666667 0.35294118 0.45490196",
    "ANSIBrightWhiteColor": "0.18823529 0.20784314 0.23137255",
    "BackgroundColor": "0.96078431 0.96862745 0.98039216",
    "TextColor": "0.18823529 0.20784314 0.23137255",
    "TextBoldColor": "0.18823529 0.20784314 0.23137255",
    "CursorColor": "0.18823529 0.20784314 0.23137255",
    "SelectionColor": "0.88627451 0.89803922 0.91372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Quartz Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Quartz Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
