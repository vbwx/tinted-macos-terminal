#!/usr/bin/python3
# Cyberdyne for macOS Terminal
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
    "ANSIBlackColor": "0.03137255 0.03137255 0.03137255",
    "ANSIRedColor": "1.00000000 0.50980392 0.44705882",
    "ANSIGreenColor": "0.00000000 0.75686275 0.44705882",
    "ANSIYellowColor": "0.75686275 0.89019608 0.99607843",
    "ANSIBlueColor": "0.00000000 0.44313725 0.81176471",
    "ANSIMagentaColor": "1.00000000 0.56078431 0.99215686",
    "ANSICyanColor": "0.41960784 1.00000000 0.86274510",
    "ANSIWhiteColor": "0.94509804 0.94509804 0.94509804",
    "ANSIBrightBlackColor": "0.36862745 0.36862745 0.36862745",
    "ANSIBrightRedColor": "1.00000000 0.76862745 0.74117647",
    "ANSIBrightGreenColor": "0.83921569 0.98823529 0.72549020",
    "ANSIBrightYellowColor": "0.99607843 0.99215686 0.83529412",
    "ANSIBrightBlueColor": "0.75686275 0.89019608 0.99607843",
    "ANSIBrightMagentaColor": "1.00000000 0.69411765 0.99607843",
    "ANSIBrightCyanColor": "0.89803922 0.90196078 0.99607843",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.08235294 0.06666667 0.26666667",
    "TextColor": "0.75294118 0.75294118 0.75294118",
    "TextBoldColor": "0.75294118 0.75294118 0.75294118",
    "CursorColor": "0.75294118 0.75294118 0.75294118",
    "SelectionColor": "0.17647059 0.17647059 0.17647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cyberdyne"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cyberdyne.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
