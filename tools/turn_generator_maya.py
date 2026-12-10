import sys

import maya.standalone as standalone
standalone.initialize(name="python")

import maya.cmds as cmds


def prepare_scene(scene_filepath):
    cmds.file(new=True)

    # Chargement du perso en référence
    cmds.file(scene_filepath, reference=True)


def calculate_bounding_box(objects):

    # Calcul de la bounding box
    bbox = cmds.exactWorldBoundingBox(objects)
    return bbox


def create_camera_rig(object_bbox):

    # Créer le rig de caméra
    cam = cmds.camera(n="turn_cam1")
    cam_pivot = cmds.spaceLocator(n="turn_cam1_pivot")
    cmds.parent(cam, cam_pivot)

    xmin, ymin, zmin, xmax, ymax, zmax = object_bbox

    ampleur_objet = max([abs(xmin), abs(xmax), abs(zmin), abs(zmax)])
    cmds.move(0, 0, ampleur_objet + 20, cam, absolute=True)
    cmds.move(0, ymin + (ymax-ymin)/2, 0, cam_pivot, absolute=True)

    return cam, cam_pivot


def animate_rig(cam_pivot, turn_duration):

    # Animation du rig
    cmds.currentTime(1)
    cmds.rotate(0, 0, 0, cam_pivot, absolute=True)
    cmds.setKeyframe(cam_pivot, inTangentType="linear", outTangentType="linear")

    cmds.currentTime(turn_duration)
    cmds.rotate(0, 360, 0, cam_pivot, absolute=True)
    cmds.setKeyframe(cam_pivot, inTangentType="linear", outTangentType="linear")


def setup_render_settings(image_filename, turn_duration):

    # Setup le rendu
    cmds.setAttr("defaultResolution.width", 1024)
    cmds.setAttr("defaultResolution.height", 1024)
    cmds.setAttr("defaultRenderGlobals.imageFilePrefix", image_filename, type="string")
    cmds.setAttr("defaultRenderGlobals.startFrame", 1)
    cmds.setAttr("defaultRenderGlobals.endFrame", turn_duration)


def save_scene(scene_filepath):
    
    # Sauvgarder la scène
    cmds.file(rename=scene_filepath)
    cmds.file(save=True)


if __name__ == "__main__":
    # Exemple d'utilisation : C:\Program Files\Autodesk\Maya2025\bin\mayapy.exe turn_generator_maya.py C:/Users/freddy.clement/Desktop/mon_perso.mb C:/Users/freddy.clement/Desktop/temp_turn.mb 2sec mon_perso__turn__

    if len(sys.argv) != 5:
        print("Il manque des paramètres! La ligne de commande devrait s'écrire comme ceci :")
        print("mayapy.exe turn_generator_maya.py [scene_path] [temp_scene_turn_path] [turn_duration] [image_filename]")
    else:
        scene_path = sys.argv[1]
        temp_scene_turn_path = sys.argv[2]
        turn_duration = sys.argv[3]
        image_filename = sys.argv[4]

        prepare_scene(scene_path)
        objects = cmds.ls(type="mesh")
        bbox = calculate_bounding_box(objects)
        cam, cam_pivot = create_camera_rig(bbox)
        animate_rig(cam_pivot, turn_duration)
        setup_render_settings(image_filename, turn_duration)
        save_scene(temp_scene_turn_path)
