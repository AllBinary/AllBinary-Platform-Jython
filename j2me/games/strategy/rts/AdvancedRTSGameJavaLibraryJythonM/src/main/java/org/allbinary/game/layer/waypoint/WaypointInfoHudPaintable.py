# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable


@java_inherited_overloads
class WaypointInfoHudPaintable(SelectionHudPaintable):
    def _java_defaults(self):
        vars(self).setdefault("keyvalueDrawString", None)
        vars(self).setdefault("rtsLayerP", None)
        vars(self).setdefault("textLine2Y", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        if "keyvalueDrawString" not in vars(self): self.keyvalueDrawString = None
        self.rtsLayerP = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
        if "textLine2Y" not in vars(self): self.textLine2Y = 0
    

    def __init__(self):
        WaypointInfoHudPaintable._java_defaults(self)
        from ab.org.allbinary.graphics.draw.KeyValueDrawString import KeyValueDrawString
        super(WaypointInfoHudPaintable, self).__init__()
        WaypointInfoHudPaintable._init_fields(self)
        self.keyvalueDrawString = KeyValueDrawString("Owner: ", self.textX)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(WaypointInfoHudPaintable, self), "updateMeasurement", graphics)
        font = graphics.getFont()
        self.textLine2Y = (self.y + font.getHeight())
    

    def updateSelectionInfo(self):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        rtsLayer = self.rtsLayerP
        self.setName(rtsLayer.getName())
        self.setAnimationInterface(rtsLayer.getVerticleBuildAnimationInterface())
        self.keyvalueDrawString.update(rtsLayer.getParentLayer().getName())
    

    @java_hints(rtsLayer="RTSLayer")
    def setRtsLayer(self, rtsLayer):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        self.rtsLayerP = rtsLayer
    

    def getRtsLayer(self):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        return self.rtsLayerP
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(WaypointInfoHudPaintable, self), "paint", graphics)
        self.keyvalueDrawString.paint(graphics, self.textLine2Y)
        self.getAnimationInterface().paintXY(graphics, self.imageX, self.y)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.graphics.draw.KeyValueDrawString import KeyValueDrawString


