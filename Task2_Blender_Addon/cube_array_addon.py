bl_info = {
    "name": "Cube Array Generator",
    "author": "Student",
    "version": (1, 0),
    "blender": (3, 0, 0),
    "category": "Object",
}

import bpy

class CubePanel(bpy.types.Panel):
    bl_label = "Cube Generator"
    bl_idname = "VIEW3D_PT_cube_generator"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'CubeGen'

    def draw(self, context):
        layout = self.layout
        layout.prop(context.scene, "cube_count")
        layout.operator("object.create_cubes")
        layout.operator("object.delete_selected")

class CreateCubes(bpy.types.Operator):
    bl_idname = "object.create_cubes"
    bl_label = "Create Cubes"

    def execute(self, context):
        n = context.scene.cube_count

        if n > 20:
            self.report({'ERROR'}, "The number is out of range")
            return {'CANCELLED'}

        size = int(n ** 0.5) + 1
        count = 0

        for i in range(size):
            for j in range(size):
                if count >= n:
                    break
                bpy.ops.mesh.primitive_cube_add(size=1, location=(i*2, j*2, 0))
                count += 1

        return {'FINISHED'}

class DeleteSelected(bpy.types.Operator):
    bl_idname = "object.delete_selected"
    bl_label = "Delete Selected Cubes"

    def execute(self, context):
        bpy.ops.object.delete()
        return {'FINISHED'}

def register():
    bpy.types.Scene.cube_count = bpy.props.IntProperty(name="N", default=1)
    bpy.utils.register_class(CubePanel)
    bpy.utils.register_class(CreateCubes)
    bpy.utils.register_class(DeleteSelected)

def unregister():
    bpy.utils.unregister_class(CubePanel)
    bpy.utils.unregister_class(CreateCubes)
    bpy.utils.unregister_class(DeleteSelected)
    del bpy.types.Scene.cube_count

if __name__ == "__main__":
    register()
