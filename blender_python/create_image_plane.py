""" Reference Objecを作成


Info:
    * Author: medaka.vfx@gmail.com
    * Updated: 2025-09-25 [Tatsuya Yamagishi]
    * Created: 2025-09-25 [Tatsuya Yamagishi]
    * Client Tool: Blender 4.5.2 LTS
    * Coding : Python 3.11.x & Blender Python API 4.5.2
"""
import pathlib

import bpy


def create_image_plane(filepath: str):
    """Import a texture file into Blender.

    * Reference From: Chat GPT-4

    Args:
        filepath (str): The path to the texture file.
    """

    # 画像データを読み込み
    _img = bpy.data.images.load(filepath)

    # Empty（Imageタイプ）を追加
    bpy.ops.object.empty_add(type='IMAGE', location=(0, 0, 0))
    _ref_obj = bpy.context.active_object
    _ref_obj.data = _img   # 読み込んだ画像をセット

    # 名前をつける
    _ref_obj.name = pathlib.Path(filepath).stem



# def create_image_plane(filepath: str):
#     """Import a texture file into Blender.

#     * Reference From: Chat GPT-4
#     * ビューポートに合わせる

#     Args:
#         filepath (str): The path to the texture file.
#     """

#     # コンテキストが 3D View じゃない と動かないので、3D View を探してオーバーライドする
#     for area in bpy.context.window.screen.areas:
#         if area.type == 'VIEW_3D':
#             override = bpy.context.copy()
#             override['area'] = area
#             override['region'] = area.regions[-1]  # 最後の region は WINDOW 領域
#             bpy.ops.object.load_reference_image(override, filepath=filepath)
#             ref_obj = bpy.context.active_object
#             ref_obj.name = pathlib.Path(filepath).stem
#             return ref_obj

#     raise RuntimeError("VIEW_3D エリアが見つかりませんでした")


if __name__ == "__main__":
    print("Create Reference Object.")
    create_image_plane("/drive/test.png")