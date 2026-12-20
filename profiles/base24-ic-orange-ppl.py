#!/usr/bin/python3
# IC-Orange-PPL for macOS Terminal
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
    "ANSIRedColor": "0.75294118 0.22352941 0.00000000",
    "ANSIGreenColor": "0.63921569 0.66274510 0.00000000",
    "ANSIYellowColor": "1.00000000 0.74117647 0.32941176",
    "ANSIBlueColor": "0.74117647 0.42352941 0.00000000",
    "ANSIMagentaColor": "0.98431373 0.36470588 0.00000000",
    "ANSICyanColor": "0.96862745 0.58039216 0.00000000",
    "ANSIWhiteColor": "1.00000000 0.78431373 0.54117647",
    "ANSIBrightBlackColor": "0.56078431 0.42352941 0.25490196",
    "ANSIBrightRedColor": "1.00000000 0.54509804 0.40392157",
    "ANSIBrightGreenColor": "0.96470588 1.00000000 0.24705882",
    "ANSIBrightYellowColor": "1.00000000 0.89019608 0.43137255",
    "ANSIBrightBlueColor": "1.00000000 0.74117647 0.32941176",
    "ANSIBrightMagentaColor": "0.98823529 0.52941176 0.30980392",
    "ANSIBrightCyanColor": "0.77254902 0.59215686 0.32156863",
    "ANSIBrightWhiteColor": "0.97647059 0.97647059 0.99607843",
    "BackgroundColor": "0.14901961 0.14901961 0.14901961",
    "TextColor": "0.85098039 0.66274510 0.44313725",
    "TextBoldColor": "0.85098039 0.66274510 0.44313725",
    "CursorColor": "0.85098039 0.66274510 0.44313725",
    "SelectionColor": "0.41568627 0.30588235 0.16078431"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "IC-Orange-PPL"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "IC-Orange-PPL.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
