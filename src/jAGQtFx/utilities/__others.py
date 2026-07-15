# ==================================================================================
def convertSquareSides(values: list[int] | tuple[int] | int):
    if isinstance(values, int):        
        return values, values, values, values

    if isinstance(values, tuple):
        values = list(values)

    # Handle list
    if isinstance(values, list):
        lLen = len(values)
        if lLen == 1:
            return values[0], values[0], values[0], values[0]
        elif lLen == 2:
            return values[0], values[1], values[0], values[1]  # Left, Top, Right, Bottom
        elif lLen == 4:
            return values[0], values[1], values[2], values[3]


    raise ValueError("Square values must be an int, or a list/tuple of length 1, 2, or 4.")
