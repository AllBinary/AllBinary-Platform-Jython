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



class AbstractInputRobot(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "helpSet" not in vars(self): self.helpSet = None
    

    def __init__(self, helpSet):
        AbstractInputRobot._init_fields(self)
        self.setHelpSet(helpSet)
    

    def getHelpSet(self):
        return self.helpSet
    

    def mouseMove_j1(self, point):
        self.mouseMove(point.x, point.y)
        self.logUtil.putF("Moved Mouse To: x: " + unicode(point.x) + " y: " + unicode(point.y), self, "moveMouse")
    

    # throws Exception
    def mouseMoveToTarget_j3(self, rectangle, x, y):
        from ab.org.allbinary.input.automation.PointHelper import PointHelper
        point = PointHelper.getCenterPoint(rectangle)
        self.mouseMove(point.x + x, point.y + y)
        self.logUtil.putF("Moved Mouse To: x: " + unicode(point.x) + " y: " + unicode(point.y) + " in the middle of: " + unicode(rectangle), self, "moveMouseToTarget")
    

    # throws Exception
    def mouseMoveToTarget_j1(self, rectangle):
        self.mouseMoveToTarget(rectangle, 0, 0)

    def mouseMoveToTarget(self, *args):
        implementation = AbstractInputRobot.__dict__.get("mouseMoveToTarget_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbstractInputRobot)(*args)
        return super(AbstractInputRobot, self).mouseMoveToTarget(*args)
    

    def mouseMove_j2(self, x, y):
        raise RuntimeError()

    def mouseMove(self, *args):
        implementation = AbstractInputRobot.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbstractInputRobot)(*args)
        return super(AbstractInputRobot, self).mouseMove(*args)
    

    def setHelpSet(self, helpSet):
        self.helpSet = helpSet
# from java.awt.Point import Point
# from java.awt.Rectangle import Rectangle
# from javax.help.HelpSet import HelpSet
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


