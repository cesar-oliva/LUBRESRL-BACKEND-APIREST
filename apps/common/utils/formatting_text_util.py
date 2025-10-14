class FormatterText:
    @staticmethod
    def capitalize_first(text):
        """Capitaliza solo la primera letra del string."""
        return text.capitalize() if isinstance(text, str) else text

    @staticmethod
    def title_case(text):
        """Capitaliza cada palabra del string (útil para nombres propios)."""
        return text.title() if isinstance(text, str) else text

    @staticmethod
    def capitalize_fields(data: dict, fields: list, mode='capitalize') -> dict:
        """Aplica capitalización a una lista de campos en un diccionario, soporta paths con puntos."""
        for field_path in fields:
            keys = field_path.split('.')
            d = data
            for key in keys[:-1]:
                d = d.get(key)
                if not isinstance(d, dict):
                    d = None
                    break
            last_key = keys[-1]
            if d and last_key in d and isinstance(d[last_key], str):
                if mode == 'capitalize':
                    d[last_key] = FormatterText.capitalize_first(d[last_key])
                elif mode == 'title':
                    d[last_key] = FormatterText.title_case(d[last_key])
        return data