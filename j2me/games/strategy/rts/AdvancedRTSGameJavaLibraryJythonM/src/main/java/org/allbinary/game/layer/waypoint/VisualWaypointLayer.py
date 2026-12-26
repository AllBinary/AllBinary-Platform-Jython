# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.waypoint.WaypointLayer import WaypointLayer


@java_inherited_overloads
class VisualWaypointLayer(WaypointLayer):
    

    @java_hints(remoteInfo="RemoteInfo", parentLayer="PathFindingLayerInterface", groupInterface="list[Group]", rootName="str", name="str", animationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", proceduralAnimationInterfaceFactoryInterface="ProceduralAnimationInterfaceFactoryInterface", rectangle="Rectangle", x="int", y="int")
    def __init__(self, remoteInfo, parentLayer, groupInterface, rootName, name, animationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y):
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        super(VisualWaypointLayer, self).__init__(remoteInfo, parentLayer, groupInterface, rootName, name, animationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y)
    

    def createHudPaintable(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointInfoHudPaintableSingleton import WaypointInfoHudPaintableSingleton
        from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
        rtsLayerHudPaintable = WaypointInfoHudPaintableSingleton.getInstance()
        rtsLayerHudPaintable.setBasicColorP(self.allBinaryGameLayerManagerP.getForegroundBasicColor())
        rtsLayerHudPaintable.setRtsLayer(self)
        return rtsLayerHudPaintable
    

    def getHudPaintable(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointInfoHudPaintableSingleton import WaypointInfoHudPaintableSingleton
        from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
        rtsLayerHudPaintable = WaypointInfoHudPaintableSingleton.getInstance()
        return rtsLayerHudPaintable
# from org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo


