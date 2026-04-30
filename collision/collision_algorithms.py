import math

def check_circle_circle_collision(circle1_x, circle1_y, circle1_radius,
                                    circle2_x, circle2_y, circle2_radius):
    """
    Check for collision between two circles.
    
    Args:
        circle1_x (float): X position of first circle center
        circle1_y (float): Y position of first circle center
        circle1_radius (float): Radius of first circle
        circle2_x (float): X position of second circle center
        circle2_y (float): Y position of second circle center
        circle2_radius (float): Radius of second circle
    
    Returns:
        tuple: (collision_detected, distance, overlap)
               - collision_detected: True if circles are colliding
               - distance: Distance between centers
               - overlap: Amount of overlap (0 if no collision)
    """
    dx = circle2_x - circle1_x
    dy = circle2_y - circle1_y
    
    distance = math.sqrt(dx**2 + dy**2)
    min_distance = circle1_radius + circle2_radius
    
    if distance < min_distance:
        overlap = min_distance - distance
        return (True, distance, overlap)
    
    return (False, distance, 0)

def check_circle_rect_collision(circle_x, circle_y, circle_radius,
                                  rect_x, rect_y, rect_width, rect_height):
    """
    Check for collision between a circle and a rectangle.
    
    Args:
        circle_x (float): X position of circle center
        circle_y (float): Y position of circle center
        circle_radius (float): Radius of circle
        rect_x (float): X position of rectangle (left edge)
        rect_y (float): Y position of rectangle (top edge)
        rect_width (float): Width of rectangle
        rect_height (float): Height of rectangle
    
    Returns:
        tuple: (collision_detected, closest_x, closest_y, distance)
               - collision_detected: True if circle and rect are colliding
               - closest_x: X position of closest point on rect to circle
               - closest_y: Y position of closest point on rect to circle
               - distance: Distance from circle center to closest point
    """
    closest_x, closest_y = get_closest_point_on_rect(
        circle_x, circle_y,
        rect_x, rect_y, rect_width, rect_height
    )
    
    dx = circle_x - closest_x
    dy = circle_y - closest_y
    distance = math.sqrt(dx**2 + dy**2)
    
    collision_detected = distance < circle_radius
    
    return (collision_detected, closest_x, closest_y, distance)

def get_closest_point_on_rect(point_x, point_y,
                                rect_x, rect_y, rect_width, rect_height):
    """
    Get the closest point on a rectangle to a given point.
    
    Args:
        point_x (float): X position of the point
        point_y (float): Y position of the point
        rect_x (float): X position of rectangle (left edge)
        rect_y (float): Y position of rectangle (top edge)
        rect_width (float): Width of rectangle
        rect_height (float): Height of rectangle
    
    Returns:
        tuple: (closest_x, closest_y) closest point on rectangle
    """
    rect_right = rect_x + rect_width
    rect_bottom = rect_y + rect_height
    
    closest_x = max(rect_x, min(point_x, rect_right))
    closest_y = max(rect_y, min(point_y, rect_bottom))
    
    return (closest_x, closest_y)

def check_point_in_circle(point_x, point_y, circle_x, circle_y, circle_radius):
    """
    Check if a point is inside a circle.
    
    Args:
        point_x (float): X position of the point
        point_y (float): Y position of the point
        circle_x (float): X position of circle center
        circle_y (float): Y position of circle center
        circle_radius (float): Radius of circle
    
    Returns:
        bool: True if point is inside circle
    """
    dx = point_x - circle_x
    dy = point_y - circle_y
    distance_squared = dx**2 + dy**2
    
    return distance_squared <= circle_radius**2

def check_point_in_rect(point_x, point_y, rect_x, rect_y, rect_width, rect_height):
    """
    Check if a point is inside a rectangle.
    
    Args:
        point_x (float): X position of the point
        point_y (float): Y position of the point
        rect_x (float): X position of rectangle (left edge)
        rect_y (float): Y position of rectangle (top edge)
        rect_width (float): Width of rectangle
        rect_height (float): Height of rectangle
    
    Returns:
        bool: True if point is inside rectangle
    """
    rect_right = rect_x + rect_width
    rect_bottom = rect_y + rect_height
    
    return (rect_x <= point_x <= rect_right and
            rect_y <= point_y <= rect_bottom)

def check_circle_ground_collision(circle_y, circle_radius, ground_y):
    """
    Check if a circle has collided with the ground.
    
    Args:
        circle_y (float): Y position of circle center
        circle_radius (float): Radius of circle
        ground_y (float): Y position of ground
    
    Returns:
        tuple: (collision_detected, overlap)
               - collision_detected: True if circle is on or below ground
               - overlap: Amount of penetration into ground
    """
    circle_bottom = circle_y + circle_radius
    
    if circle_bottom >= ground_y:
        overlap = circle_bottom - ground_y
        return (True, overlap)
    
    return (False, 0)

def resolve_circle_rect_collision(circle_x, circle_y, circle_radius,
                                    rect_x, rect_y, rect_width, rect_height):
    """
    Resolve a collision between a circle and rectangle by pushing the circle out.
    
    Args:
        circle_x (float): X position of circle center
        circle_y (float): Y position of circle center
        circle_radius (float): Radius of circle
        rect_x (float): X position of rectangle (left edge)
        rect_y (float): Y position of rectangle (top edge)
        rect_width (float): Width of rectangle
        rect_height (float): Height of rectangle
    
    Returns:
        tuple: (new_x, new_y, penetration_x, penetration_y)
               - new_x: Resolved X position
               - new_y: Resolved Y position
               - penetration_x: X penetration amount
               - penetration_y: Y penetration amount
    """
    collision, closest_x, closest_y, distance = check_circle_rect_collision(
        circle_x, circle_y, circle_radius,
        rect_x, rect_y, rect_width, rect_height
    )
    
    if not collision:
        return (circle_x, circle_y, 0, 0)
    
    if distance < 0.0001:
        rect_center_x = rect_x + rect_width / 2
        rect_center_y = rect_y + rect_height / 2
        
        dx = circle_x - rect_center_x
        dy = circle_y - rect_center_y
        
        if abs(dx) > abs(dy):
            if dx > 0:
                return (rect_x + rect_width + circle_radius, circle_y, circle_radius, 0)
            else:
                return (rect_x - circle_radius, circle_y, circle_radius, 0)
        else:
            if dy > 0:
                return (circle_x, rect_y + rect_height + circle_radius, 0, circle_radius)
            else:
                return (circle_x, rect_y - circle_radius, 0, circle_radius)
    
    dx = circle_x - closest_x
    dy = circle_y - closest_y
    
    length = math.sqrt(dx**2 + dy**2)
    if length > 0:
        nx = dx / length
        ny = dy / length
    else:
        nx, ny = 0, -1
    
    penetration = circle_radius - distance
    new_x = circle_x + nx * penetration
    new_y = circle_y + ny * penetration
    
    return (new_x, new_y, nx * penetration, ny * penetration)
