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
# package org.allbinary.game.ag.layer.pickup.health

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.health.HealthVisitorInterface import HealthVisitorInterface
from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


@java_inherited_overloads
class HealLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryLayer, HealthVisitorInterface))
    

    def __init__(self):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.view.ViewPosition import ViewPosition
        super(HealLayer, self).__init__(StringUtil.getInstance().EMPTY_STRING, Rectangle(PointFactory.getInstance().ZERO_ZERO, 0, 0), ViewPosition.getInstanceD())
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    @java_hints(healthInterface="HealthInterface")
    def visit(self, healthInterface):
        from ab.org.allbinary.game.health.HealthInterface import HealthInterface
        if java_predicate(healthInterface, "isAlive"):
            healthInterface.healMax()
        else:
            self.logUtil.putF("Heal attempt on dead: Does not currently occur", self, "visit")
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.health.HealthInterface import HealthInterface
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.view.ViewPosition import ViewPosition


