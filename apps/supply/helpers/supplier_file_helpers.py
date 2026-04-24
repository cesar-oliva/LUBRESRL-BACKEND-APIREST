
@staticmethod
def is_valid_line(line: str) -> bool:
    return bool(line.strip()) and line[0].isdigit()

@staticmethod
def extract_cuit(line): return line[0:11].strip()

@staticmethod
def extract_cond(line):
    seg = line[11:16]
    return seg[2].strip() if len(seg) >= 3 else ""

@staticmethod
def extract_conv(line): return line[16:18].strip()

@staticmethod
def extract_desde(line): return line[20:28].strip()

@staticmethod
def extract_hasta(line): return line[30:38].strip()

@staticmethod
def extract_denominacion(line): return line[40:192].rstrip()

@staticmethod
def extract_percentage(line):
    return _parse_percentage(line[192:197])