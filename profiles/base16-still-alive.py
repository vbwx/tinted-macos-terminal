#!/usr/bin/python3
# Still Alive for macOS Terminal
# License: MIT
# Scheme author: Derrick McKee (derrick.mckee@gmail.com), Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.83921569 0.83921569 0.83921569",
    "ANSIRedColor": "0.84705882 0.00000000 0.00000000",
    "ANSIGreenColor": "0.18823529 0.65882353 0.37647059",
    "ANSIYellowColor": "1.00000000 0.94117647 0.09411765",
    "ANSIBlueColor": "0.21176471 0.36862745 1.00000000",
    "ANSIMagentaColor": "0.56470588 0.21176471 1.00000000",
    "ANSICyanColor": "0.21176471 0.82745098 1.00000000",
    "ANSIWhiteColor": "0.20000000 0.12156863 0.12941176",
    "ANSIBrightBlackColor": "0.63921569 0.63921569 0.63921569",
    "ANSIBrightRedColor": "0.84705882 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.18823529 0.65882353 0.37647059",
    "ANSIBrightYellowColor": "1.00000000 0.94117647 0.09411765",
    "ANSIBrightBlueColor": "0.21176471 0.36862745 1.00000000",
    "ANSIBrightMagentaColor": "0.56470588 0.21176471 1.00000000",
    "ANSIBrightCyanColor": "0.21176471 0.82745098 1.00000000",
    "ANSIBrightWhiteColor": "0.07843137 0.04705882 0.05098039",
    "BackgroundColor": "0.94117647 0.94117647 0.94117647",
    "TextColor": "0.29803922 0.21960784 0.23137255",
    "TextBoldColor": "0.29803922 0.21960784 0.23137255",
    "CursorColor": "0.29803922 0.21960784 0.23137255",
    "SelectionColor": "0.74117647 0.74117647 0.74117647"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Still Alive"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Still Alive.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
