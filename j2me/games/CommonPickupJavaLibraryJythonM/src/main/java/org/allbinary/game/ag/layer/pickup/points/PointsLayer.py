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
# package org.allbinary.game.ag.layer.pickup.points

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


@java_inherited_overloads
class PointsLayer(AllBinaryLayer):
    def _java_defaults(self):
        vars(self).setdefault("points", 0)

    def _init_fields(self):
        if "points" not in vars(self): self.points = 0
    

    @java_hints(points="int")
    def __init__(self, points):
        PointsLayer._java_defaults(self)
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.view.ViewPosition import ViewPosition
        super(PointsLayer, self).__init__(StringUtil.getInstance().EMPTY_STRING, Rectangle(PointFactory.getInstance().ZERO_ZERO, 0, 0), ViewPosition.getInstanceD())
        PointsLayer._init_fields(self)
        self.points = points
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    @java_hints(scoreableInterface="ScoreableInterface")
    def visit(self, scoreableInterface):
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        scoreableInterface.addPoints(self.points)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.view.ViewPosition import ViewPosition


