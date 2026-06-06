from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController


app = Ursina()

grass_texture = load_texture("grass.png")

player = FirstPersonController()
Sky()

boxes = []

class Voxel(Button):
    def __init__(self, position=(0,0,0)):
        super().__init__(
            parent=scene,
            model="cube",
            texture=grass_texture,
            color=color.white,
            position=position,
            origin_y=0.5,
        )

for x in range(20):
    for z in range(20):
        voxel = Voxel(position=(x,0,z))
        boxes.append(voxel)


def input(key):
    hovered_block = mouse.hovered_entity

    if not hovered_block:
        return
    
    if key == "left mouse down":
        new_block = Voxel(position=hovered_block.position + mouse.normal)
        boxes.append(new_block)

    elif key == "right mouse down":
        if hovered_block in boxes:
            boxes.remove(hovered_block)
            destroy(hovered_block)


app.run()