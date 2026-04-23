import os

def build_supplier_iibb_withholding_paths(base_dir: str, folder_name: str):

    if not base_dir:
        raise ValueError("base_dir no puede ser vacío")

    os.makedirs(base_dir, exist_ok=True)

    return (
        os.path.join(base_dir, f"{folder_name}.txt"),
        os.path.join(base_dir, f"{folder_name}.json"),
    )