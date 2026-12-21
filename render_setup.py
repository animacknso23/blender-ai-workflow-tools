
import bpy

def setup_architectural_render():
    scene = bpy.context.scene

    # Cycles render engine
    scene.render.engine = 'CYCLES'

    # High-quality sampling
    scene.cycles.samples = 256
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.use_denoising = True

    # 4K render resolution
    scene.render.resolution_x = 3840
    scene.render.resolution_y = 2160
    scene.render.resolution_percentage = 100

    # Image output settings
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_depth = '16'
    scene.render.film_transparent = False

    print("Architectural render settings applied.")

setup_architectural_render()
