
import bpy
from mathutils import Vector

def setup_architectural_lighting():
    scene = bpy.context.scene
    name = "Architectural_Soft_Light"

    if scene.objects.get(name):
        print("Architectural light already exists.")
        return

    light_data = bpy.data.lights.new(
        name=name,
        type='AREA'
    )

    light_data.energy = 500
    light_data.shape = 'DISK'
    light_data.size = 3.0
    light_data.color = (1.0, 0.95, 0.88)

    light_object = bpy.data.objects.new(
        name, light_data
    )

    scene.collection.objects.link(light_object)

    light_object.location = (
        scene.cursor.location + Vector((0, 0, 3))
    )

    light_object.rotation_euler = (0, 0, 0)

    print("Architectural lighting setup completed.")

setup_architectural_lighting()
