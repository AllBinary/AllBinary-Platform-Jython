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
# package org.allbinary.game.ag.layer.hud.basic.score

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ag.layer.hud.basic.NumberStringHud import NumberStringHud


@java_inherited_overloads
class ScoreHudWidget(NumberStringHud):
    

    # throws Exception
    @staticmethod
    @java_hints(maxscore="int", location="int", direction="int")
    def getInstance(maxscore, location, direction):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        return ScoreHudWidget(maxscore, location, direction, 2, BasicColorFactory.getInstance().GREY)
    

    @java_hints(maxscore="int", location="int", direction="int", bufferZone="int", basicColor="BasicColor")
    def __init__(self, maxscore, location, direction, bufferZone, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ScoreHudWidget, self).__init__("Pts ", maxscore, location, direction, bufferZone, basicColor)
        self.updateMaxHeight = 14
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        font = graphics.getFont()
        self.updateMaxWidth = font.getSize() * 5
        java_super_call(super(ScoreHudWidget, self), "updateMeasurement", graphics)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


