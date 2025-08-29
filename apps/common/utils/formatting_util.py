class Formatter:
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
        """Aplica capitalización a una lista de campos en un diccionario."""
        for field in fields:
            if field in data and isinstance(data[field], str):
                if mode == 'capitalize':
                    data[field] = Formatter.capitalize_first(data[field])
                elif mode == 'title':
                    data[field] = Formatter.title_case(data[field])
        return data