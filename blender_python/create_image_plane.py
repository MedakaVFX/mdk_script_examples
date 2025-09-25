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

    Reference From: Chat GPT-4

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


if __name__ == "__main__":
    print("Create Reference Object.")
    create_image_plane("/drive/test.png")