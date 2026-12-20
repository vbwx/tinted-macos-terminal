#!/usr/bin/python3
# Lumina Harbor Light for macOS Terminal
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
    "ANSIBlackColor": "0.96470588 0.93333333 0.88235294",
    "ANSIRedColor": "0.54901961 0.10980392 0.11372549",
    "ANSIGreenColor": "0.09803922 0.47058824 0.30196078",
    "ANSIYellowColor": "0.63529412 0.37254902 0.02352941",
    "ANSIBlueColor": "0.01568627 0.40784314 0.64313725",
    "ANSIMagentaColor": "0.40392157 0.34509804 0.65882353",
    "ANSICyanColor": "0.01568627 0.40784314 0.44313725",
    "ANSIWhiteColor": "0.30196078 0.27843137 0.23529412",
    "ANSIBrightBlackColor": "0.85490196 0.82352941 0.77647059",
    "ANSIBrightRedColor": "0.39607843 0.12156863 0.11372549",
    "ANSIBrightGreenColor": "0.00000000 0.38431373 0.23529412",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.32941176 0.52549020",
    "ANSIBrightMagentaColor": "0.44313725 0.23137255 0.49019608",
    "ANSIBrightCyanColor": "0.00000000 0.32549020 0.35294118",
    "ANSIBrightWhiteColor": "0.10980392 0.17647059 0.30980392",
    "BackgroundColor": "0.98431373 0.96078431 0.92549020",
    "TextColor": "0.10980392 0.17647059 0.30980392",
    "TextBoldColor": "0.10980392 0.17647059 0.30980392",
    "CursorColor": "0.10980392 0.17647059 0.30980392",
    "SelectionColor": "0.92156863 0.88627451 0.83921569"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Harbor Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Harbor Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
