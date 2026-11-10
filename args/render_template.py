def render_template(template_string, **context):
    """
    Заменяет плейсхолдеры вида {{key}} на значения из context.
    """
    result_string = template_string
    for key, value in context.items():
        placeholder = f"{{{{ {key} }}}}"  # Двойные скобки для f-строки
        result_string = result_string.replace(placeholder, str(value))
    return result_string


# Пример использования
template = "Здравствуйте, {{ user }}! Ваша последняя активность была {{ date }}."
rendered = render_template(template, user="Иван", date="2023-10-26")
print(rendered)
