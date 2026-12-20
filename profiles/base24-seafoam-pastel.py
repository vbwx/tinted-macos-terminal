#!/usr/bin/python3
# Seafoam Pastel for macOS Terminal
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
    "ANSIBlackColor": "0.45882353 0.45882353 0.45882353",
    "ANSIRedColor": "0.50980392 0.36470588 0.30196078",
    "ANSIGreenColor": "0.44313725 0.54901961 0.38039216",
    "ANSIYellowColor": "0.47450980 0.76470588 0.81176471",
    "ANSIBlueColor": "0.30196078 0.48235294 0.50980392",
    "ANSIMagentaColor": "0.54117647 0.44313725 0.40392157",
    "ANSICyanColor": "0.44313725 0.57647059 0.57647059",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.62352941 0.62352941 0.62352941",
    "ANSIBrightRedColor": "0.81176471 0.57647059 0.47450980",
    "ANSIBrightGreenColor": "0.59607843 0.85098039 0.66666667",
    "ANSIBrightYellowColor": "0.98039216 0.90588235 0.61568627",
    "ANSIBrightBlueColor": "0.47450980 0.76470588 0.81176471",
    "ANSIBrightMagentaColor": "0.83921569 0.69803922 0.63137255",
    "ANSIBrightCyanColor": "0.67843137 0.87843137 0.87843137",
    "ANSIBrightWhiteColor": "0.87843137 0.87843137 0.87843137",
    "BackgroundColor": "0.14117647 0.20392157 0.20392157",
    "TextColor": "0.79215686 0.79215686 0.79215686",
    "TextBoldColor": "0.79215686 0.79215686 0.79215686",
    "CursorColor": "0.79215686 0.79215686 0.79215686",
    "SelectionColor": "0.54117647 0.54117647 0.54117647"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Seafoam Pastel"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Seafoam Pastel.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
