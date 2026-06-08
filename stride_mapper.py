STRIDE_MAP = {
    "frontend": [
        "Spoofing",
        "Tampering",
        "Information Disclosure"
    ],

    "authentication": [
        "Spoofing",
        "Information Disclosure",
        "Elevation of Privilege"
    ],

    "authorization": [
        "Elevation of Privilege",
        "Tampering"
    ],

    "backend": [
        "Tampering",
        "Information Disclosure",
        "Denial of Service"
    ],

    "database": [
        "Information Disclosure",
        "Tampering",
        "Denial of Service"
    ],

    "admin_panel": [
        "Spoofing",
        "Elevation of Privilege",
        "Information Disclosure"
    ],

    "file_storage": [
        "Tampering",
        "Information Disclosure",
        "Denial of Service"
    ],

    "external_services": [
        "Information Disclosure",
        "Tampering",
        "Denial of Service"
    ],

    "logging": [
        "Repudiation",
        "Information Disclosure"
    ],

    "deployment": [
        "Information Disclosure",
        "Tampering",
        "Denial of Service"
    ]
}


def get_stride_threats(components):
    """
    Maps detected components to STRIDE threats.
    """

    threats = {}

    for component in components:

        if component in STRIDE_MAP:
            threats[component] = STRIDE_MAP[component]

    return threats