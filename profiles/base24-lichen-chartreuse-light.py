#!/usr/bin/python3
# Lichen Chartreuse Light for macOS Terminal
# License: MIT
# Scheme author: Aaron Colichia (https://aaron.colichia.org/)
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
    "ANSIBlackColor": "0.92549020 0.93725490 0.90588235",
    "ANSIRedColor": "0.63921569 0.27843137 0.25098039",
    "ANSIGreenColor": "0.18431373 0.45490196 0.38431373",
    "ANSIYellowColor": "0.31372549 0.41960784 0.16078431",
    "ANSIBlueColor": "0.20784314 0.43137255 0.54117647",
    "ANSIMagentaColor": "0.43137255 0.33725490 0.53725490",
    "ANSICyanColor": "0.20784314 0.39607843 0.41176471",
    "ANSIWhiteColor": "0.13725490 0.14117647 0.12549020",
    "ANSIBrightBlackColor": "0.40784314 0.44313725 0.38039216",
    "ANSIBrightRedColor": "0.63921569 0.27843137 0.25098039",
    "ANSIBrightGreenColor": "0.31372549 0.41960784 0.16078431",
    "ANSIBrightYellowColor": "0.52941176 0.36862745 0.12549020",
    "ANSIBrightBlueColor": "0.23137255 0.42745098 0.52549020",
    "ANSIBrightMagentaColor": "0.54117647 0.30980392 0.40392157",
    "ANSIBrightCyanColor": "0.24705882 0.39215686 0.39215686",
    "ANSIBrightWhiteColor": "0.08235294 0.08627451 0.07450980",
    "BackgroundColor": "0.96078431 0.96862745 0.94901961",
    "TextColor": "0.17647059 0.18823529 0.16862745",
    "TextBoldColor": "0.17647059 0.18823529 0.16862745",
    "CursorColor": "0.17647059 0.18823529 0.16862745",
    "SelectionColor": "0.81176471 0.89411765 0.68235294"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lichen Chartreuse Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lichen Chartreuse Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
