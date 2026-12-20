#!/usr/bin/python3
# Kibble for macOS Terminal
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
    "ANSIBlackColor": "0.30196078 0.30196078 0.30196078",
    "ANSIRedColor": "0.78039216 0.00000000 0.19215686",
    "ANSIGreenColor": "0.16078431 0.81176471 0.07450980",
    "ANSIYellowColor": "0.59215686 0.64313725 0.96862745",
    "ANSIBlueColor": "0.20392157 0.28627451 0.81960784",
    "ANSIMagentaColor": "0.51764706 0.00000000 1.00000000",
    "ANSICyanColor": "0.02745098 0.59607843 0.67058824",
    "ANSIWhiteColor": "0.88627451 0.81960784 0.89019608",
    "ANSIBrightBlackColor": "0.48627451 0.46666667 0.48627451",
    "ANSIBrightRedColor": "0.94117647 0.08235294 0.47058824",
    "ANSIBrightGreenColor": "0.42352941 0.87843137 0.36078431",
    "ANSIBrightYellowColor": "0.95294118 0.96862745 0.61960784",
    "ANSIBrightBlueColor": "0.59215686 0.64313725 0.96862745",
    "ANSIBrightMagentaColor": "0.76862745 0.58431373 0.94117647",
    "ANSIBrightCyanColor": "0.40784314 0.94901961 0.87843137",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.05490196 0.06274510 0.03921569",
    "TextColor": "0.75294118 0.70196078 0.75294118",
    "TextBoldColor": "0.75294118 0.70196078 0.75294118",
    "CursorColor": "0.75294118 0.70196078 0.75294118",
    "SelectionColor": "0.35294118 0.35294118 0.35294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Kibble"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Kibble.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
