"""Cycles macro shot of a fictional transit token and paper ticket."""
import math
from pathlib import Path

import bpy
from mathutils import Vector

out = Path(__file__).resolve().parents[1] / "out/studio"
assets = out / "film"
assets.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 20
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = False
scene.render.resolution_x, scene.render.resolution_y = 1440, 640
scene.render.resolution_percentage = 100
scene.world = bpy.data.worlds.new("Midnight")
scene.world.color = (.033, .054, .085)
scene.render.filepath = str(assets / "ticket.png")


def material(name, color, metal, rough, strength):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Metallic"].default_value = metal
    bsdf.inputs["Roughness"].default_value = rough
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 180
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = .015
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs[0], bsdf.inputs["Normal"])
    return mat


brass = material("Brass", (.66, .31, .076), .85, .29, .18)
edge = material("Relief", (.88, .57, .19), .79, .24, .12)
base = material("Cloth", (.012, .053, .066), .0, .58, .55)
paper = material("Ticket", (.87, .78, .68), 0, .74, .16)
photo = paper.node_tree.nodes.new("ShaderNodeTexImage")
photo.image = bpy.data.images.load(str(out / "ticket.png"))
paper.node_tree.links.new(photo.outputs[0], paper.node_tree.nodes["Principled BSDF"].inputs[0])
bpy.ops.mesh.primitive_plane_add(size=30)
bpy.context.object.data.materials.append(base)
bpy.ops.mesh.primitive_plane_add(size=2, location=(-.28, .18, .02), rotation=(0, 0, .12))
slip = bpy.context.object
slip.scale = (3.65, 3.65*.43, 1)
slip.data.materials.append(paper)
slip.modifiers.new("Card", "SOLIDIFY").thickness = .018

x, y, z = 1.12, -.24, .021
bpy.ops.wm.ply_import(filepath=str(out / "token.ply"))
body = bpy.context.object
body.location = (x, y, z)
body.data.materials.append(brass)
for radius in (.225, .71, .916):
    bpy.ops.mesh.primitive_torus_add(major_radius=radius, minor_radius=.014,
        major_segments=128, minor_segments=10, location=(x, y, z+.137))
    bpy.context.object.data.materials.append(edge)

for i in range(48):
    a = math.tau*i/48
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x+.54*math.sin(a), y+.54*math.cos(a), z+.14))
    mark = bpy.context.object
    mark.rotation_euler.z = -a
    mark.scale = (.019, .26 if i%3 else .41, .019)
    mark.data.materials.append(edge)

for i, char in enumerate("SEOUL * HAN RAIL * 1988 * "):
    a = math.tau*i/26 - .72
    bpy.ops.object.text_add(location=(x+.81*math.sin(a), y+.81*math.cos(a), z+.136))
    letter = bpy.context.object
    letter.rotation_euler.z = -a
    letter.data.body = char
    letter.data.size = .16
    letter.data.align_x = letter.data.align_y = "CENTER"
    letter.data.extrude = .009
    letter.data.bevel_depth = .002
    letter.data.materials.append(edge)


def light(location, target, power, color, width, height):
    bpy.ops.object.light_add(type="AREA", location=location)
    obj = bpy.context.object
    obj.rotation_euler = (Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()
    obj.data.energy = power
    obj.data.color = color
    obj.data.shape = "RECTANGLE"
    obj.data.size = width
    obj.data.size_y = height


light((3, 3, 3), (1, 0, 0), 295, (1, .52, .24), 2, 1)
light((-4, 1, 3), (0, 0, 0), 235, (.20, .59, 1), 4, 2)
light((1, -3, 1), (1, 0, 0), 45, (1,.56,.23), 3, .2)
bpy.ops.object.camera_add(location=(-.4, -5.4, 7.2))
cam = scene.camera = bpy.context.object
focus = Vector((.05, -.07, .10))
cam.rotation_euler = (focus-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.lens = 37
cam.data.dof.use_dof = True
cam.data.dof.focus_distance = (Vector((x, y, .15))-cam.location).length
cam.data.dof.aperture_fstop = .28
bpy.ops.render.render(write_still=True)
