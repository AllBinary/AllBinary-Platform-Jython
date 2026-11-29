# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.paint.ColorFillBasePaintable import ColorFillBasePaintable


@java_inherited_overloads
class ColorFillPaintable(ColorFillBasePaintable):
    def _java_defaults(self):
        vars(self).setdefault("displayInfoSingleton", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
    

    def __init__(self, basicColor):
        ColorFillPaintable._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ColorFillPaintable, self).__init__(basicColor)
        ColorFillPaintable._init_fields(self)
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.setColor(self.colorP)
        graphics.fillRect(0, 0, self.displayInfoSingleton.getLastWidth(), self.displayInfoSingleton.getLastHeight())
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


