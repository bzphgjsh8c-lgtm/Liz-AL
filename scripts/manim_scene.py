"""Trace the planar projection of the Blender trefoil, without LaTeX."""
from math import cos, sin, tau

import numpy as np
from manim import Create, Dot, MoveAlongPath, ParametricFunction, Scene, Text, UP, linear


class Orbit(Scene):
    def construct(self):
        self.camera.background_color = "#080E22"
        title = Text("LIZ-AL    /    TREFOIL", font="DejaVu Sans", font_size=24, color="#E3ECFF").to_edge(UP)
        curve = ParametricFunction(
            lambda t: np.array([sin(t) + 2 * sin(2 * t), cos(t) - 2 * cos(2 * t), 0]),
            t_range=(0, tau),
            stroke_width=9,
        ).set_stroke(color=["#42FFE7", "#7B85FF", "#ED86FF"])
        marker = Dot(curve.get_start(), radius=0.12, color="#FFF3B0").set_z_index(1)
        self.add(title, curve.copy().set_stroke(opacity=0.16), marker)
        self.play(Create(curve), MoveAlongPath(marker, curve), run_time=2, rate_func=linear)
        self.wait(0.4)
