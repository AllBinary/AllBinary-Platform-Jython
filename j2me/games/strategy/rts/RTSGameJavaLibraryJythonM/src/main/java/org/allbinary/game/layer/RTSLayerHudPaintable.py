# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable


@java_inherited_overloads
class RTSLayerHudPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(SelectionHudPaintable, UpdateMyFontInterface))
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("weaponProperties", None)
        vars(self).setdefault("rtsLayer", None)
        vars(self).setdefault("costY", 0)
        vars(self).setdefault("costY1", 0)
        vars(self).setdefault("fontHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.weaponProperties = StringUtil.getInstance().getArrayInstance()
        self.rtsLayer = CollidableDestroyableDamageableLayer.getNullInstance()
        if "costY" not in vars(self): self.costY = 0
        if "costY1" not in vars(self): self.costY1 = 0
        if "fontHeight" not in vars(self): self.fontHeight = 0
    

    @staticmethod
    def getInstance():
        return RTSLayerHudPaintable.instance
    

    def __init__(self):
        RTSLayerHudPaintable._java_defaults(self)
        super(RTSLayerHudPaintable, self).__init__()
        RTSLayerHudPaintable._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        java_super_call(super(RTSLayerHudPaintable, self), "updateMeasurement", graphics)
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        self.costY1 = ((_jw if [_jw for _jw in (self.y + ((len(self.weaponProperties) + 1) * self.fontHeight),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        if not (java_predicate(AndroidUtil, "isAndroid")):
            self.costY = self.costY1
        else:
            self.costY = ((_jw if [_jw for _jw in (self.y + ((len(self.weaponProperties) + 2) * self.fontHeight),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    def updateSelectionInfo(self):
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        self.setName(self.getRtsLayer().getName())
        partInterface = self.getRtsLayer().getPartInterfaceArray()[0]
        self.weaponProperties = partInterface.getWeaponProperties().toStringArray()
        self.myFontProcessor = self.updateMyFontProcessor
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(RTSLayerHudPaintable, self), "paint", graphics)
        size = len(self.weaponProperties)
        for index in range(0, size):
            graphics.drawString(self.weaponProperties[index], self.textX, (_jw if [_jw for _jw in (self.y + ((index + 1) * self.fontHeight),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
    

    @java_hints(rtsLayer="RTSLayer")
    def setRtsLayer(self, rtsLayer):
        self.rtsLayer = rtsLayer
    

    def getRtsLayer(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        return self.rtsLayer
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart


def _RTSLayerHudPaintable_instance():
    return RTSLayerHudPaintable()

lazy_static(RTSLayerHudPaintable, "instance", _RTSLayerHudPaintable_instance)

