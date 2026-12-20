#!/usr/bin/python3
# Warm Neon for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.88627451 0.26274510 0.27058824",
    "ANSIGreenColor": "0.21960784 0.69411765 0.22352941",
    "ANSIYellowColor": "0.47843137 0.56470588 0.83529412",
    "ANSIBlueColor": "0.25882353 0.37647059 0.77254902",
    "ANSIMagentaColor": "0.97254902 0.12156863 0.98431373",
    "ANSICyanColor": "0.16078431 0.72941176 0.82745098",
    "ANSIWhiteColor": "0.81568627 0.72156863 0.63921569",
    "ANSIBrightBlackColor": "0.94901961 0.92156863 0.90196078",
    "ANSIBrightRedColor": "0.90980392 0.43529412 0.44313725",
    "ANSIBrightGreenColor": "0.60784314 0.75294118 0.56078431",
    "ANSIBrightYellowColor": "0.86666667 0.85098039 0.47450980",
    "ANSIBrightBlueColor": "0.47843137 0.56470588 0.83529412",
    "ANSIBrightMagentaColor": "0.96470588 0.45490196 0.72549020",
    "ANSIBrightCyanColor": "0.36862745 0.81960784 0.89411765",
    "ANSIBrightWhiteColor": "0.84705882 0.78431373 0.73333333",
    "BackgroundColor": "0.24705882 0.24705882 0.24705882",
    "TextColor": "0.86274510 0.78823529 0.72941176",
    "TextBoldColor": "0.86274510 0.78823529 0.72941176",
    "CursorColor": "0.86274510 0.78823529 0.72941176",
    "SelectionColor": "0.99215686 0.98823529 0.98823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Warm Neon"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Warm Neon.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
