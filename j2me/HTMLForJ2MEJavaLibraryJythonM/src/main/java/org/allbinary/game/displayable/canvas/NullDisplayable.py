# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.lcdui.Canvas import Canvas


#HTMLForJ2ME
@java_inherited_overloads
class NullDisplayable(Canvas):
    SINGLETON = None
    def _java_defaults(self):
        vars(self).setdefault("baseGameStatistics", None)

    def _init_fields(self):
        from ab.org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
        self.baseGameStatistics = GameStatisticsFactory.getInstance()
    

    @staticmethod
    def getInstance():
        return NullDisplayable.SINGLETON
    

    def __init__(self):
        NullDisplayable._java_defaults(self)
        super(NullDisplayable, self).__init__()
        NullDisplayable._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.baseGameStatistics.nextRefresh()
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.canvas.BaseGameStatistics import BaseGameStatistics
# from org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory


def _NullDisplayable_SINGLETON():
    return NullDisplayable()

lazy_static(NullDisplayable, "SINGLETON", _NullDisplayable_SINGLETON)

