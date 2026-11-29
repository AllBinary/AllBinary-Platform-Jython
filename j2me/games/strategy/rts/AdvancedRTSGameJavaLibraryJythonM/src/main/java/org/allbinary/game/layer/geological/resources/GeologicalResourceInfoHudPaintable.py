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
# package org.allbinary.game.layer.geological.resources

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.waypoint.WaypointInfoHudPaintable import WaypointInfoHudPaintable


@java_inherited_overloads
class GeologicalResourceInfoHudPaintable(WaypointInfoHudPaintable):
    RESOURCES = "Resources: "
    def _java_defaults(self):
        vars(self).setdefault("keyvalueDrawString", None)
        vars(self).setdefault("fontHeight", 0)

    def _init_fields(self):
        if "keyvalueDrawString" not in vars(self): self.keyvalueDrawString = None
        self.fontHeight = 0
    

    def __init__(self):
        GeologicalResourceInfoHudPaintable._java_defaults(self)
        from ab.org.allbinary.graphics.draw.KeyValueDrawCharArray import KeyValueDrawCharArray
        super(GeologicalResourceInfoHudPaintable, self).__init__()
        GeologicalResourceInfoHudPaintable._init_fields(self)
        self.keyvalueDrawString = KeyValueDrawCharArray(GeologicalResourceInfoHudPaintable.RESOURCES, self.textX)
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(GeologicalResourceInfoHudPaintable, self), "updateMeasurement", graphics)
        font = graphics.getFont()
        self.fontHeight = (2 * font.getHeight())
    

    def updateSelectionInfo(self):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(GeologicalResourceInfoHudPaintable, self), "updateSelectionInfo")
        rtsLayer = self.rtsLayerP
        list_ = rtsLayer.geographicMapCellPositionAreaBase.getOccupyingGeographicMapCellPositionList()
        total = 0
        index = list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            geographicMapCellPosition = list_.get(index)
            total += geographicMapCellPosition.getGeologicalResource().getTotal()
        self.keyvalueDrawString.update(self.getPrimitiveLongUtil().getCharArray(total), self.getPrimitiveLongUtil().getCurrentTotalDigits())
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(GeologicalResourceInfoHudPaintable, self), "paint", graphics)
        self.keyvalueDrawString.paint(graphics, (self.y + self.fontHeight))
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.graphics.draw.KeyValueDrawCharArray import KeyValueDrawCharArray


