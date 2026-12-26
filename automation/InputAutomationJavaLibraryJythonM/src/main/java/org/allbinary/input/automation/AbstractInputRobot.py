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
# package org.allbinary.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AbstractInputRobot(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "helpSet" not in vars(self): self.helpSet = None
    

    @java_hints(helpSet="HelpSet")
    def __init__(self, helpSet):
        AbstractInputRobot._init_fields(self)
        self.setHelpSet(helpSet)
    

    def getHelpSet(self):
        return self.helpSet
    

    @java_hints(point="Point")
    def mouseMove_j1(self, point):
        self.mouseMove(point.x, point.y)
        self.logUtil.putF("Moved Mouse To: x: " + java_str(point.x) + " y: " + java_str(point.y), self, "moveMouse")
    

    # throws Exception
    @java_hints(rectangle="Rectangle", x="int", y="int")
    def mouseMoveToTarget_j3(self, rectangle, x, y):
        from ab.org.allbinary.input.automation.PointHelper import PointHelper
        point = PointHelper.getCenterPoint(rectangle)
        self.mouseMove(point.x + x, point.y + y)
        self.logUtil.putF("Moved Mouse To: x: " + java_str(point.x) + " y: " + java_str(point.y) + " in the middle of: " + java_str(rectangle), self, "moveMouseToTarget")
    

    # throws Exception
    @java_hints(rectangle="Rectangle")
    def mouseMoveToTarget_j1(self, rectangle):
        self.mouseMoveToTarget(rectangle, 0, 0)

    def mouseMoveToTarget(self, *args):
        implementation = AbstractInputRobot.__dict__.get("mouseMoveToTarget_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbstractInputRobot)(*args)
        return super(AbstractInputRobot, self).mouseMoveToTarget(*args)
    

    @java_hints(x="int", y="int")
    def mouseMove_j2(self, x, y):
        raise RuntimeError()

    def mouseMove(self, *args):
        implementation = AbstractInputRobot.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbstractInputRobot)(*args)
        return super(AbstractInputRobot, self).mouseMove(*args)
    

    @java_hints(helpSet="HelpSet")
    def setHelpSet(self, helpSet):
        self.helpSet = helpSet
# from java.awt.Point import Point
# from java.awt.Rectangle import Rectangle
# from javax.help.HelpSet import HelpSet
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


