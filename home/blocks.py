from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock


class HeadingBlock(blocks.StructBlock):
    text = blocks.CharBlock(max_length=160)
    level = blocks.ChoiceBlock(
        choices=[("h2", "Large section heading"), ("h3", "Smaller heading")],
        default="h2",
    )
    anchor = blocks.CharBlock(
        required=False,
        max_length=60,
        help_text="Optional anchor id so you can link straight to this section.",
    )

    class Meta:
        icon = "title"
        template = "home/blocks/heading.html"


class ParagraphBlock(blocks.RichTextBlock):
    class Meta:
        icon = "doc-full"
        template = "home/blocks/paragraph.html"


class QuoteBlock(blocks.StructBlock):
    quote = blocks.TextBlock()
    name = blocks.CharBlock(max_length=100, required=False)
    detail = blocks.CharBlock(max_length=140, required=False)

    class Meta:
        icon = "openquote"
        template = "home/blocks/quote.html"


class ImageBlock(blocks.StructBlock):
    image = ImageChooserBlock()
    caption = blocks.CharBlock(max_length=200, required=False)
    wide = blocks.BooleanBlock(required=False, default=True)

    class Meta:
        icon = "image"
        template = "home/blocks/image.html"


class CalloutBlock(blocks.StructBlock):
    title = blocks.CharBlock(max_length=120)
    text = blocks.TextBlock()
    style = blocks.ChoiceBlock(
        choices=[
            ("tip", "Crew tip (green)"),
            ("note", "Good to know (butter)"),
            ("warning", "Heads up (orange)"),
        ],
        default="tip",
    )

    class Meta:
        icon = "help"
        template = "home/blocks/callout.html"


class ChecklistBlock(blocks.StructBlock):
    title = blocks.CharBlock(max_length=140, required=False)
    items = blocks.ListBlock(blocks.CharBlock(max_length=220))

    class Meta:
        icon = "list-ul"
        template = "home/blocks/checklist.html"


class BodyBlock(blocks.StreamBlock):
    heading = HeadingBlock()
    paragraph = ParagraphBlock()
    quote = QuoteBlock()
    image = ImageBlock()
    callout = CalloutBlock()
    checklist = ChecklistBlock()

    class Meta:
        icon = "doc-full"
