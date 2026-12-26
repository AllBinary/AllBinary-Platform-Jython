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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.ProcessPaintable import ProcessPaintable


@java_inherited_overloads
class GameCanvasPaintHelper(ProcessPaintable):
    def _java_defaults(self):
        vars(self).setdefault("gameCanvas", None)

    def _init_fields(self):
        if "gameCanvas" not in vars(self): self.gameCanvas = None
    

    @java_hints(gameCanvas="AllBinaryGameCanvas")
    def __init__(self, gameCanvas):
        GameCanvasPaintHelper._java_defaults(self)
        super(GameCanvasPaintHelper, self).__init__()
        GameCanvasPaintHelper._init_fields(self)
        self.gameCanvas = gameCanvas
    

    def process(self):
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.gameCanvas.draw(graphics)
# from javax.microedition.lcdui.Graphics import Graphics


