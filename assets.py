from PIL import Image, ImageDraw, ImageFont


icon_size = (512, 512)
icon = Image.new("RGBA", icon_size, (255, 255, 255, 255))

mauve = (224, 176, 255)
lace = (255, 240, 245)

gradient = Image.new("RGBA", icon_size)
draw_gradient = ImageDraw.Draw(gradient)

for y in range(icon_size[1]):
    r = int(mauve[0] + (lace[0] - mauve[0]) * (y / icon_size[1]))  # Red channel
    g = int(mauve[1] + (lace[1] - mauve[1]) * (y / icon_size[1]))  # Green channel
    b = int(mauve[2] + (lace[2] - mauve[2]) * (y / icon_size[1]))  # Blue channel

    color = (r, g, b, 255)

    draw_gradient.line([(0, y), (icon_size[0], y)], fill=color)

icon.paste(gradient)

draw = ImageDraw.Draw(icon)

border_width = 10
draw.rectangle(
    [border_width, border_width, icon_size[0] - border_width, icon_size[1] - border_width],
    outline="black",
    width=border_width,
)

font_size = 200
font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
font = ImageFont.truetype(font_path, font_size)

text = "ASM"

text_bbox = font.getbbox(text)
text_width = text_bbox[2] - text_bbox[0]
text_height = text_bbox[3] - text_bbox[1]

text_position = ((icon_size[0] - text_width) // 2, (icon_size[1] - text_height) // 2 - 40)

draw.text(text_position, text, font=font, fill="black")

icon.save("assembly_compiler_icon.png")
print("Icon saved as assembly_compiler_icon.png")
