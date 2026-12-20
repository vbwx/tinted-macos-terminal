#!/usr/bin/python3
# Cerulean Signal Dark for macOS Terminal
# License: MIT
# Scheme author: Aaron Colichia (https://aaron.colichia.org/)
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
    "ANSIBlackColor": "0.07450980 0.10980392 0.16078431",
    "ANSIRedColor": "1.00000000 0.54117647 0.60392157",
    "ANSIGreenColor": "0.43921569 0.88235294 0.69019608",
    "ANSIYellowColor": "0.88627451 0.78431373 0.37254902",
    "ANSIBlueColor": "0.49019608 0.82745098 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.45490196 0.83137255",
    "ANSICyanColor": "0.34509804 0.85098039 0.87450980",
    "ANSIWhiteColor": "0.94509804 0.96470588 0.98823529",
    "ANSIBrightBlackColor": "0.56078431 0.62745098 0.70980392",
    "ANSIBrightRedColor": "1.00000000 0.54117647 0.60392157",
    "ANSIBrightGreenColor": "0.43921569 0.88235294 0.69019608",
    "ANSIBrightYellowColor": "0.88627451 0.78431373 0.37254902",
    "ANSIBrightBlueColor": "0.49019608 0.82745098 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.45490196 0.83137255",
    "ANSIBrightCyanColor": "0.34509804 0.85098039 0.87450980",
    "ANSIBrightWhiteColor": "0.96862745 0.97647059 0.98823529",
    "BackgroundColor": "0.06274510 0.09019608 0.13333333",
    "TextColor": "0.86274510 0.90196078 0.94901961",
    "TextBoldColor": "0.86274510 0.90196078 0.94901961",
    "CursorColor": "0.86274510 0.90196078 0.94901961",
    "SelectionColor": "0.09019608 0.22745098 0.35294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cerulean Signal Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cerulean Signal Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
