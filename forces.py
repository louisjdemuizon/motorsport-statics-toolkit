"""
Core statics and dynamics functions:
resultant forces, moments, equilibrium, circular motion, impact/spring compression.
"""

import math


def resultant_force(forces):
    """
    forces: list of (Fx, Fy) tuples in Newtons
    returns: dict with magnitude (N) and angle (degrees from +x axis)
    """
    fx_total = sum(f[0] for f in forces)
    fy_total = sum(f[1] for f in forces)
    magnitude = math.hypot(fx_total, fy_total)
    angle = math.degrees(math.atan2(fy_total, fx_total))
    return {"Fx": fx_total, "Fy": fy_total, "magnitude": magnitude, "angle_deg": angle}


def moment_about_point(force, position, point=(0, 0)):
    """
    2D moment of a force about a point.
    force: (Fx, Fy) in N
    position: (x, y) point of application, in m
    point: (x, y) point to take moment about, in m
    returns: moment in N.m (positive = counter-clockwise)
    """
    rx = position[0] - point[0]
    ry = position[1] - point[1]
    return rx * force[1] - ry * force[0]


def check_equilibrium(forces, moments, tol=1e-6):
    """
    forces: list of (Fx, Fy)
    moments: list of moment values (N.m)
    returns: dict showing sum Fx, Fy, M and whether system is in equilibrium
    """
    sum_fx = sum(f[0] for f in forces)
    sum_fy = sum(f[1] for f in forces)
    sum_m = sum(moments)
    is_equilibrium = abs(sum_fx) < tol and abs(sum_fy) < tol and abs(sum_m) < tol
    return {
        "sum_Fx": sum_fx,
        "sum_Fy": sum_fy,
        "sum_M": sum_m,
        "equilibrium": is_equilibrium,
    }


def critical_speed_friction(radius, mu, g=9.81):
    """
    Max speed for a vehicle/object on a circular path without sliding,
    assuming friction provides all the centripetal force.
    radius: m, mu: coefficient of friction
    returns: max speed in m/s
    """
    return math.sqrt(mu * g * radius)


def required_friction_coefficient(speed, radius, g=9.81):
    """
    Minimum friction coefficient required to maintain circular motion
    at a given speed and radius.
    speed: m/s, radius: m
    returns: mu (dimensionless)
    """
    return (speed ** 2) / (radius * g)


def spring_compression_from_impact(mass, velocity, k):
    """
    Spring compression from an impact, using energy conservation
    (ignoring losses): 0.5*m*v^2 = 0.5*k*x^2
    mass: kg, velocity: m/s, k: spring stiffness N/m
    returns: compression distance in m
    """
    return velocity * math.sqrt(mass / k)
