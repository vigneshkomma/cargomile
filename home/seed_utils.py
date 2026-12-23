from __future__ import annotations

from pathlib import Path

from django.core.files.images import ImageFile
from wagtail.images.models import Image

ASSET_DIR = Path(__file__).resolve().parent / "seed_assets" / "images"

ALT_TEXT = {
    "hero-move": "A smiling Cargomile mover in a bandana carries a blanket-wrapped green sofa across a sunlit city street with a box truck parked behind him.",
    "couch-street": "Two Cargomile movers carry a green velvet sofa along a city sidewalk.",
    "sofa-inside": "A Cargomile mover in a teal work shirt guiding a green velvet sofa through a bright apartment.",
    "boxes-sunroom": "Two movers carry cardboard boxes through a sunny, empty living room on moving day.",
    "couple-boxes": "A smiling couple holding moving boxes and a houseplant in their new living room.",
    "boxes-apartment": "A woman sitting on the floor wrapping a box among stacks of moving boxes.",
    "loading-van": "A mover in a red and blue jacket loading cardboard boxes into a white cargo van.",
    "delivery-van": "A white cargo van with its door open while a mover loads boxes outside a house.",
    "workers-loading": "Two warehouse workers passing boxes into the back of a truck.",
    "delivery-worker": "A delivery driver in a cap carrying boxes past a delivery van.",
    "pickup": "A white pickup truck on a desert highway at dusk.",
    "semi-fleet": "Three white semi trucks travelling along a highway at golden hour.",
    "semi-dusk": "A white semi truck on a highway at dusk.",
    "semi-red": "A red freight truck on an open desert highway.",
    "forklift": "A forklift operator moving stacked pallets inside a distribution warehouse.",
    "warehouse": "A worker organizing boxes on shelves in a busy warehouse aisle.",
    "warehouse-wide": "An industrial warehouse filled with neatly stacked cardboard boxes on blue pallets.",
    "loading-dock": "A delivery truck at a dimly lit warehouse loading dock.",
    "truck-boxes": "The open back of a white box truck filled with packages and a hand truck on a city street.",
    "office-packing": "Three colleagues packing products into branded boxes around a table in a studio office.",
    "office-leaving": "A professional carrying a box of desk items through a modern office on moving day.",
    "box-carry": "A mover carrying a sturdy box marked 'this side up' through an open doorway.",
    "boxes-living": "Cardboard moving boxes stacked in a bright apartment living room.",
    "film-crew": "Production crew adjusting lighting equipment on a truck at night.",
    "mover-smile": "A smiling mover leaning on a stack of moving boxes.",
    "mover-carry": "A mover carrying two cardboard boxes through a sunlit room.",
    "mover-warehouse": "A warehouse worker in a beanie and work vest at the controls of a forklift.",
    "ops-clipboard": "A warehouse team member in a grey uniform holding a clipboard among packing shelves.",
    "van-street": "A white delivery van parked outside a modern office building.",
    "couple-relax": "A couple relaxing on a green sofa surrounded by moving boxes.",
    "face-1": "Portrait of a smiling man.",
    "face-2": "Portrait of a smiling woman with dark hair.",
    "face-3": "Portrait of a smiling man in a white shirt.",
    "face-4": "Portrait of a smiling woman in a grey blazer.",
    "face-5": "Portrait of a smiling woman.",
    "face-6": "Portrait of a bearded man.",
    "house-modern": "A modern white family home with native landscaping.",
    "truck-road": "A white truck driving on an open highway under a blue sky.",
    "box-truck": "A clean white cab-over box truck parked on a city street.",
    "box-truck-large": "A white Ford cutaway box truck parked in a lot.",
}


def import_images(clear=False) -> dict[str, Image]:
    if clear:
        Image.objects.all().delete()
    images: dict[str, Image] = {}
    for path in sorted(ASSET_DIR.glob("*.jpg")):
        key = path.stem
        title = ALT_TEXT.get(key, key.replace("-", " ").capitalize())[:250]
        existing = Image.objects.filter(title=title).first()
        if existing:
            images[key] = existing
            continue
        with path.open("rb") as fh:
            img = Image(title=title, file=ImageFile(fh, name=path.name))
            img.description = ALT_TEXT.get(key, key.replace("-", " ").capitalize())
            img.save()
            images[key] = img
    return images


def pic(image: Image | None, spec: str, alt: str = "", css_class: str = "", sizes: str = "100vw", loading: str = "lazy"):
    """Build the context for includes/picture.html."""
    if not image:
        return {"image": None, "alt": alt, "css_class": css_class, "sizes": sizes, "loading": loading}
    return {"image": image, "spec": spec, "alt": alt or image.description or "", "css_class": css_class, "sizes": sizes, "loading": loading}
