from datetime import datetime, date

class FormatterDate:

    @staticmethod
    def format_date_to_yyyymmdd(date_input):
        if isinstance(date_input, str):
            try:
                date_obj = datetime.strptime(date_input, '%Y-%m-%d').date()
            except ValueError:
                raise ValueError("Invalid date string format. Expected 'YYYY-MM-DD'")
        elif isinstance(date_input, datetime):
            date_obj = date_input.date()
        elif isinstance(date_input, date):
            date_obj = date_input
        else:
            raise TypeError("Input must be a date, datetime, or date string")
        
        return date_obj.strftime('%Y%m%d')