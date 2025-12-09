from django import template

register = template.Library()

@register.filter
def get_random_color(servicio):
    """
    Retorna un color consistente para cada servicio según su ID.
    """
    colors = ["#FFB6C1", "#FFD700", "#87CEFA", "#98FB98", "#FFA07A", "#DDA0DD"]
    try:
        index = servicio.id % len(colors)
    except AttributeError:
        # Por si no hay id, retorna un color aleatorio
        import random
        return random.choice(colors)
    return colors[index]

