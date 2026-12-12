# motorsport-statics-toolkit
# Motorsport Statics & Dynamics Toolkit

A small Python toolkit for solving common statics and dynamics problems in mechanical/motorsport engineering: resultant forces, moments, equilibrium of brackets, circular motion with friction, and impact/spring compression.

Built while studying Motorsport Engineering (Oxford Brookes University), as a practical companion to coursework in statics & dynamics.

## Features
- Resultant force and moment calculations (2D)
- Equilibrium checks for simple bracket/support systems
- Circular motion under friction (critical speed, required friction coefficient)
- Impact and spring compression (energy methods)

## Usage
```bash
pip install -r requirements.txt
python example_usage.py
```

## Example
```python
from forces import resultant_force

result = resultant_force([(100, 0), (0, 150), (-50, 30)])
print(result)  # magnitude and angle of resultant
```

## License
MIT
