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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class RTSLayerCompositePaintable(Paintable):
    def _java_defaults(self):
        vars(self).setdefault("upgradeCost", None)
        vars(self).setdefault("downGradeCost", None)
        vars(self).setdefault("UPGRADE", None)
        vars(self).setdefault("DOWNGRADE", None)
        vars(self).setdefault("upgradableRTSLayerHudPaintable", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.upgradeCost = StringUtil.getInstance().EMPTY_STRING
        self.downGradeCost = StringUtil.getInstance().EMPTY_STRING
        self.UPGRADE = "Up: $"
        self.DOWNGRADE = "Down: $-"
        if "upgradableRTSLayerHudPaintable" not in vars(self): self.upgradableRTSLayerHudPaintable = None
    

    @java_hints(upgradableRTSLayerHudPaintable="UpgradableRTSLayerHudPaintable")
    def __init__(self, upgradableRTSLayerHudPaintable):
        RTSLayerCompositePaintable._java_defaults(self)
        super(RTSLayerCompositePaintable, self).__init__()
        RTSLayerCompositePaintable._init_fields(self)
        self.upgradableRTSLayerHudPaintable = upgradableRTSLayerHudPaintable
    

    @java_hints(rtsLayer="RTSLayer")
    def update(self, rtsLayer):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if java_predicate(rtsLayer, "isUpgradeable"):
            self.setUpgradeCost(unicode(StringMaker().append(self.UPGRADE).appendint(int(rtsLayer.getUpgradeCost()))))
        else:
            self.setUpgradeCost(StringUtil.getInstance().EMPTY_STRING)
        if java_predicate(rtsLayer, "isDowngradeable"):
            self.setDownGradeCost(unicode(StringMaker().append(self.DOWNGRADE).appendint(int(rtsLayer.getDowngradeCost()))))
        else:
            self.setDownGradeCost(StringUtil.getInstance().EMPTY_STRING)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawString(self.getDownGradeCost(), self.upgradableRTSLayerHudPaintable.textX, self.upgradableRTSLayerHudPaintable.costY1, 0)
        graphics.drawString(self.getUpgradeCost(), self.upgradableRTSLayerHudPaintable.textX, self.upgradableRTSLayerHudPaintable.costY, 0)
    

    @java_hints(upgradeCost="str")
    def setUpgradeCost(self, upgradeCost):
        self.upgradeCost = upgradeCost
    

    def getUpgradeCost(self):
        return self.upgradeCost
    

    @java_hints(downGradeCost="str")
    def setDownGradeCost(self, downGradeCost):
        self.downGradeCost = downGradeCost
    

    def getDownGradeCost(self):
        return self.downGradeCost
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


