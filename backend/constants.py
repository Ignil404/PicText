FONT_REGISTRY: dict[str, str] = {
    # Normalized keys (lowercase, no spaces) -> filename
    "roboto": "Roboto-Regular.ttf",
    "robotobold": "Roboto-Bold.ttf",
    "impact": "Impact.ttf",
    "arial": "Arial.ttf",
    "comicsans": "ComicSans.ttf",
    "timesnewroman": "TimesNewRoman.ttf",
    "couriernew": "CourierNew.ttf",
    "opensans": "OpenSans-Regular.ttf",
    # Template fonts (Google Fonts)
    "fredoka": "Fredoka-Regular.ttf",
    "nunito": "Nunito-Regular.ttf",
    "pacifico": "Pacifico-Regular.ttf",
    "lobster": "Lobster-Regular.ttf",
    "caveat": "Caveat-Regular.ttf",
    "permanentmarker": "PermanentMarker-Regular.ttf",
    "satisfy": "Satisfy-Regular.ttf",
    "comfortaa": "Comfortaa-Regular.ttf",
    "rubikmonoone": "RubikMonoOne-Regular.ttf",
    "inter": "Inter-Regular.ttf",
}

RESOLUTION_MAP: dict[str, tuple[int, int]] = {
    "sd": (640, 480),
    "hd": (1920, 1080),
    "4k": (3840, 2160),
}
