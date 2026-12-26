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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable


@java_inherited_overloads
class RTSLayerInfoPaintable(InitUpdatePaintable):
    def _java_defaults(self):
        vars(self).setdefault("initUpdatePaintable", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.paint.NullInitUpdatePaintable import NullInitUpdatePaintable
        self.initUpdatePaintable = NullInitUpdatePaintable.getInstance()
    

    def __init__(self):
        RTSLayerInfoPaintable._java_defaults(self)
        super(RTSLayerInfoPaintable, self).__init__()
        RTSLayerInfoPaintable._init_fields(self)
    

    def update(self):
        self.initUpdatePaintable.update()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.initUpdatePaintable.paint(graphics)
    

    @java_hints(hudPaintable="InitUpdatePaintable")
    def updateRTSLayerInfoInit(self, hudPaintable):
        self.initUpdatePaintable = hudPaintable
    

    @java_hints(hudPaintable="SelectionHudPaintable")
    def updateRTSLayerInfoSelection(self, hudPaintable):
        hudPaintable.updateSelectionInfo()
        self.initUpdatePaintable = hudPaintable
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.paint.NullInitUpdatePaintable import NullInitUpdatePaintable


