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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.layer.RTSLayerCompositePaintable import RTSLayerCompositePaintable


@java_inherited_overloads
class UpgradableWideRTSLayerPaintable(RTSLayerCompositePaintable):
    def _java_defaults(self):
        vars(self).setdefault("cost", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.cost = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(upgradableRTSLayerHudPaintable="UpgradableRTSLayerHudPaintable")
    def __init__(self, upgradableRTSLayerHudPaintable):
        UpgradableWideRTSLayerPaintable._java_defaults(self)
        super(UpgradableWideRTSLayerPaintable, self).__init__(upgradableRTSLayerHudPaintable)
        UpgradableWideRTSLayerPaintable._init_fields(self)
    

    @java_hints(rtsLayer="RTSLayer")
    def update(self, rtsLayer):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        java_super_call(super(UpgradableWideRTSLayerPaintable, self), "update", rtsLayer)
        self.setCost(unicode(StringMaker().append(self.getUpgradeCost()).append(CommonSeps.getInstance().SPACE).append(self.getDownGradeCost())))
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawString(self.getCost(), self.upgradableRTSLayerHudPaintable.textX, self.upgradableRTSLayerHudPaintable.costY, 0)
    

    @java_hints(cost="str")
    def setCost(self, cost):
        self.cost = cost
    

    def getCost(self):
        return self.cost
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


