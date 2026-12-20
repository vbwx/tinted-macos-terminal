#!/usr/bin/python3
# DanQing Light for macOS Terminal
# License: MIT
# Scheme author: Wenhan Zhu (Cosmos) (zhuwenhan950913@gmail.com)
# Scheme system: base16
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.92549020 0.96470588 0.94901961",
    "ANSIRedColor": "0.97647059 0.56470588 0.43529412",
    "ANSIGreenColor": "0.54117647 0.70196078 0.38039216",
    "ANSIYellowColor": "0.94117647 0.76078431 0.22352941",
    "ANSIBlueColor": "0.69019608 0.64313725 0.89019608",
    "ANSIMagentaColor": "0.80000000 0.64313725 0.89019608",
    "ANSICyanColor": "0.18823529 0.87450980 0.95294118",
    "ANSIWhiteColor": "0.26274510 0.28235294 0.27450980",
    "ANSIBrightBlackColor": "0.79215686 0.84705882 0.82352941",
    "ANSIBrightRedColor": "0.97647059 0.56470588 0.43529412",
    "ANSIBrightGreenColor": "0.54117647 0.70196078 0.38039216",
    "ANSIBrightYellowColor": "0.94117647 0.76078431 0.22352941",
    "ANSIBrightBlueColor": "0.69019608 0.64313725 0.89019608",
    "ANSIBrightMagentaColor": "0.80000000 0.64313725 0.89019608",
    "ANSIBrightCyanColor": "0.18823529 0.87450980 0.95294118",
    "ANSIBrightWhiteColor": "0.17647059 0.18823529 0.18431373",
    "BackgroundColor": "0.98823529 0.99607843 0.99215686",
    "TextColor": "0.35294118 0.37647059 0.36470588",
    "TextBoldColor": "0.35294118 0.37647059 0.36470588",
    "CursorColor": "0.35294118 0.37647059 0.36470588",
    "SelectionColor": "0.87843137 0.94117647 0.93725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "DanQing Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "DanQing Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
