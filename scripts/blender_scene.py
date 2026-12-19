"""Render a braided trefoil in a small CPU-only Cycles studio."""
from math import cos, sin, tau
from pathlib import Path

import os
import bpy
from mathutils import Vector


OUTPUT = Path(__file__).resolve().parents[1] / "out" / os.getenv("LIZ_BLENDER_DIR", "") / "blender.png"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 8
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = False
scene.render.resolution_x = 960
scene.render.resolution_y = 540
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = str(OUTPUT)
scene.world = bpy.data.worlds.new("Midnight")
scene.world.color = (0.004, 0.008, 0.024)


def trefoil(t):
    return Vector((1.38 * (sin(t) + 2 * sin(2 * t)),
                   cos(t) - 2 * cos(2 * t), -sin(3 * t)))


def strand(label, color, radius, offset, angle):
    curve = bpy.data.curves.new(label, type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 5
    line = curve.splines.new("POLY")
    count = 512
    line.points.add(count - 1)
    line.use_cyclic_u = True
    for i, point in enumerate(line.points):
        t = tau * i / count
        tangent = (trefoil(t + .001) - trefoil(t - .001)).normalized()
        normal = tangent.cross(Vector((0, 0, 1))).normalized()
        binormal = tangent.cross(normal)
        phase = angle + 5 * t
        position = trefoil(t) + offset * (normal * cos(phase) + binormal * sin(phase))
        point.co = (*position, 1)
    material = bpy.data.materials.new(label)
    material.use_nodes = True
    shader = material.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Metallic"].default_value = .46
    shader.inputs["Roughness"].default_value = .24
    shader.inputs["Coat Weight"].default_value = .36
    curve.materials.append(material)
    scene.collection.objects.link(bpy.data.objects.new(label, curve))


strand("Lagoon", (.028, .63, .65), .33, 0, 0)
strand("Iris", (.45, .31, .99), .20, .54, .4)
strand("Azure", (.045, .18, .76), .145, .49, 1.25)
strand("Coral", (.99, .12, .065), .067, .43, 1.84)
strand("Glacier", (.51, .97, 1), .095, .46, 3.5)
strand("Ocean", (.014, .32, .73), .15, .51, 4.18)
strand("Lilac", (.79, .59, 1), .055, .42, 4.79)


def softbox(position, watts, size, color):
    bpy.ops.object.light_add(type="AREA", location=position)
    light = bpy.context.object
    light.rotation_euler = (-light.location).to_track_quat("-Z", "Y").to_euler()
    light.data.energy = watts
    light.data.shape = "RECTANGLE"
    light.data.size, light.data.size_y = size
    light.data.color = color


softbox((-4, 5, 6), 1000, (6, 3), (1, .93, .94))
softbox((6, 1, 3), 800, (6, 2), (.6, .8, 1))
softbox((1, -6, 0), 660, (5, 1), (1, .53, .54))
softbox((0, 4, -4), 950, (7, 2), (.48, .66, 1))
bpy.ops.object.camera_add(location=(0, -.41, 14))
scene.camera = bpy.context.object
scene.camera.data.type = "ORTHO"
scene.camera.data.ortho_scale = 13.5

# Preserve strand edges when smoothing the low-sample render on Blender 4.x
# builds without Open Image Denoise (including Debian's packaged Blender).
if bpy.app.version < (5, 0, 0):
    scene.view_layers[0].use_pass_normal = True
    scene.use_nodes = True
    tree = scene.node_tree
    render = tree.nodes.get("Render Layers")
    smooth = tree.nodes.new("CompositorNodeBilateralblur")
    smooth.sigma_color = .13
    smooth.sigma_space = .8
    tree.links.new(render.outputs["Image"], smooth.inputs[0])
    tree.links.new(render.outputs["Normal"], smooth.inputs[1])
    tree.links.new(smooth.outputs[0], tree.nodes.get("Composite").inputs[0])

bpy.ops.render.render(write_still=True)
