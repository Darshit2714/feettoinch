def split(feet_inches):
    parts = feet_inches.split(" ")
    feet = float(parts[0])
    inch = float(parts[1])
    return (feet,inch)


def convert(feet, inch):
    meters = feet*0.3048 + inch*0.0254
    return meters
