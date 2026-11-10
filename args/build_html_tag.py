def build_html_tag(tag_name, **attrs):
    """
    Создает строку HTML-тега на основе имени и атрибутов.
    """
    attributes_str = " ".join(f'{key}="{value}"' for key, value in attrs.items())

    # Добавляем пробел перед атрибутами, если они есть
    if attributes_str:
        attributes_str = " " + attributes_str

    return f"<{tag_name}{attributes_str}>"


# Пример использования
link = build_html_tag("a", href="https://example.com", target="_blank")
print(link)

image = build_html_tag("img", src="image.jpg", alt="An image")
print(image)

empty_div = build_html_tag("div")
print(empty_div)  # Вывод: <div>
