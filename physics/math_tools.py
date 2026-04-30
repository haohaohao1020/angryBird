import math

def calculate_distance(point1, point2):
    """
    Calculate the Euclidean distance between two points.
    
    Args:
        point1 (tuple): First point (x, y)
        point2 (tuple): Second point (x, y)
    
    Returns:
        float: Distance between the two points
    """
    return math.sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)

def calculate_angle(point1, point2):
    """
    Calculate the angle between two points in radians.
    
    Args:
        point1 (tuple): First point (x, y)
        point2 (tuple): Second point (x, y)
    
    Returns:
        float: Angle in radians
    """
    return math.atan2(point2[1] - point1[1], point2[0] - point1[0])

def vector_to_components(magnitude, angle):
    """
    Convert a vector from magnitude and angle to x and y components.
    
    Args:
        magnitude (float): Magnitude of the vector
        angle (float): Angle of the vector in radians
    
    Returns:
        tuple: (vx, vy) components
    """
    vx = magnitude * math.cos(angle)
    vy = magnitude * math.sin(angle)
    return (vx, vy)

def components_to_vector(vx, vy):
    """
    Convert x and y components to magnitude and angle.
    
    Args:
        vx (float): X component
        vy (float): Y component
    
    Returns:
        tuple: (magnitude, angle) where angle is in radians
    """
    magnitude = math.sqrt(vx**2 + vy**2)
    angle = math.atan2(vy, vx)
    return (magnitude, angle)

def clamp(value, min_value, max_value):
    """
    Clamp a value between minimum and maximum.
    
    Args:
        value (float): Value to clamp
        min_value (float): Minimum allowed value
        max_value (float): Maximum allowed value
    
    Returns:
        float: Clamped value
    """
    return max(min_value, min(max_value, value))
