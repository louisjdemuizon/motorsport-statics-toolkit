from forces import (
    resultant_force,
    moment_about_point,
    check_equilibrium,
    critical_speed_friction,
    required_friction_coefficient,
    spring_compression_from_impact,
)

# Example 1: resultant of three forces
forces = [(100, 0), (0, 150), (-50, 30)]
print("Resultant force:", resultant_force(forces))

# Example 2: moment of a force about the origin
m = moment_about_point(force=(0, -200), position=(1.5, 0))
print("Moment about origin (N.m):", m)

# Example 3: equilibrium check
forces_list = [(100, 0), (-100, 0), (0, 50), (0, -50)]
moments_list = [20, -20]
print("Equilibrium check:", check_equilibrium(forces_list, moments_list))

# Example 4: circular motion on a corner with friction
v_max = critical_speed_friction(radius=30, mu=0.9)
print(f"Max cornering speed: {v_max:.2f} m/s")

mu_needed = required_friction_coefficient(speed=20, radius=25)
print(f"Required friction coefficient: {mu_needed:.3f}")

# Example 5: impact and spring compression
x = spring_compression_from_impact(mass=5, velocity=3, k=20000)
print(f"Spring compression: {x*1000:.2f} mm")
