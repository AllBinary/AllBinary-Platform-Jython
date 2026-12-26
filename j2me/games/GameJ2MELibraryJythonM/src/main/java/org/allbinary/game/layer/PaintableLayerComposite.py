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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class PaintableLayerComposite(Paintable):
    def _java_defaults(self):
        vars(self).setdefault("paintableArray", None)

    def _init_fields(self):
        if "paintableArray" not in vars(self): self.paintableArray = None
    

    @java_hints(paintableArray="list[Layer]")
    def __init__(self, paintableArray):
        PaintableLayerComposite._java_defaults(self)
        from ab.org.allbinary.layer.Layer import Layer
        super(PaintableLayerComposite, self).__init__()
        PaintableLayerComposite._init_fields(self)
        self.paintableArray = paintableArray
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        index = len(self.paintableArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.paintableArray[index].paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        paintableInterface = None
        index = len(self.paintableArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            paintableInterface = self.paintableArray[index]
            paintableInterface.paintThreed(graphics)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
# from org.allbinary.layer.Layer import Layer


