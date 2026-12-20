#!/usr/bin/python3
# Lumina Aurora Light for macOS Terminal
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
    "ANSIBlackColor": "0.91372549 0.95686275 0.95294118",
    "ANSIRedColor": "0.58039216 0.16470588 0.15686275",
    "ANSIGreenColor": "0.00784314 0.42745098 0.26274510",
    "ANSIYellowColor": "0.62352941 0.38039216 0.08627451",
    "ANSIBlueColor": "0.25882353 0.35686275 0.47843137",
    "ANSIMagentaColor": "0.45882353 0.30980392 0.64705882",
    "ANSICyanColor": "0.00000000 0.45098039 0.52549020",
    "ANSIWhiteColor": "0.25490196 0.29019608 0.28627451",
    "ANSIBrightBlackColor": "0.80392157 0.84705882 0.84313725",
    "ANSIBrightRedColor": "0.42745098 0.16078431 0.14901961",
    "ANSIBrightGreenColor": "0.00000000 0.34117647 0.20392157",
    "ANSIBrightYellowColor": "0.52549020 0.30588235 0.00392157",
    "ANSIBrightBlueColor": "0.09019608 0.27450980 0.49019608",
    "ANSIBrightMagentaColor": "0.45098039 0.22745098 0.43137255",
    "ANSIBrightCyanColor": "0.00000000 0.36470588 0.42745098",
    "ANSIBrightWhiteColor": "0.08627451 0.19607843 0.21176471",
    "BackgroundColor": "0.94901961 0.98039216 0.97647059",
    "TextColor": "0.08627451 0.19607843 0.21176471",
    "TextBoldColor": "0.08627451 0.19607843 0.21176471",
    "CursorColor": "0.08627451 0.19607843 0.21176471",
    "SelectionColor": "0.86666667 0.91372549 0.90588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Aurora Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Aurora Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
