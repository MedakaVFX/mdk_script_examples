""" テクチャーをインポートするスクリプト

* カレントマテリアルスロットにテクスチャを読み込み
* Reference from: ChatGPT-4.5

Info:
    * Author: medaka.vfx@gmail.com
    * Updated: 2025-09-25 [Tatsuya Yamagishi]
    * Created: 2025-09-25 [Tatsuya Yamagishi]
    * Client Tool: Blender 4.5.2 LTS
    * Coding : Python 3.11.x & Blender Python API 4.5.2
"""

import bpy


def import_texture(filepath: str):
    """Import a texture file into Blender.

    Args:
        filepath (str): The path to the texture file.
    """
    _obj = bpy.context.active_object
    _active_index = _obj.active_material_index

    _mat = bpy.context.active_object.material_slots[_active_index].material
    _img = bpy.data.images.load(filepath)


    _mat.use_nodes=True 

    #setup the node_tree and links as you would manually on shader Editor
    #to define an image texture for a material

    _material_output = _mat.node_tree.nodes.get('Material Output')
    _principled_BSDF = _mat.node_tree.nodes.get('Principled BSDF')

    _tex_node = _mat.node_tree.nodes.new('ShaderNodeTexImage')
    _tex_node.image = _img

    # _mat.node_tree.links.new(_tex_node.outputs['Color'], _principled_BSDF.inputs['Base Color'])


if __name__ == "__main__":
    print("This is a template file.")
    import_texture("path/to/your/texture.jpg")