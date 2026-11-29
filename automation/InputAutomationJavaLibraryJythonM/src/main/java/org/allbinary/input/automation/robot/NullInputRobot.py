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
# package org.allbinary.input.automation.robot

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.AbstractInputRobot import AbstractInputRobot
from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface


@java_inherited_overloads
class NullInputRobot(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbstractInputRobot, InputRobotInterface))
    LIBRARY_NAME = "null"
    NAME = "NULL"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        NullInputRobot._java_defaults(self)
        super(NullInputRobot, self).__init__(None)
        NullInputRobot._init_fields(self)
    

    def getName(self):
        return NullInputRobot.NAME
    

    def getHelpSet(self):
        return None
    

    def getMousePoint(self):
        from ab.org.allbinary.input.automation.PointFactory import PointFactory
        return PointFactory.getInstance(0, 0)
    

    def keyPress(self, keycode):
        self.logUtil.putF("KeyCode: " + unicode(keycode), self, "keyPress")
    

    def keyRelease(self, keycode):
        self.logUtil.putF("KeyCode: " + unicode(keycode), self, "keyRelease")
    

    def mouseMove_j2(self, x, y):
        self.logUtil.putF("X: " + unicode(x) + " Y: " + unicode(y), self, "mouseMove")
    

    def mousePress(self, buttons):
        self.logUtil.putF("Buttons: " + unicode(buttons), self, "mousePress")
    

    def mouseRelease(self, buttons):
        self.logUtil.putF("Buttons: " + unicode(buttons), self, "mouseRelease")
    

    def createScreenCapture(self, screenRect):
        return None
    

    def delay(self, ms):
        pass
    

    def getAutoDelay(self):
        return -1
    

    def getPixelColor(self, x, y):
        return None
    

    def isAutoWaitForIdle(self):
        return False
    

    def mouseWheel(self, wheelAmt):
        pass
    

    def setAutoDelay(self, ms):
        pass
    

    def setAutoWaitForIdle(self, isOn):
        pass
    

    def toString(self):
        return "DirectXWindowsInputRobot"

    def __str__(self):
        return self.toString()
    

    def waitForIdle(self):
        pass
    

    def mouseMove_j1(self, point):
        java_super_call(super(NullInputRobot, self), "mouseMove", point)

    def mouseMove(self, *args):
        implementation = NullInputRobot.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullInputRobot)(*args)
        return super(NullInputRobot, self).mouseMove(*args)
    

    # throws Exception
    def mouseMoveToTarget_j1(self, rectangle):
        java_super_call(super(NullInputRobot, self), "mouseMoveToTarget", rectangle)
    

    # throws Exception
    def mouseMoveToTarget_j3(self, rectangle, x, y):
        java_super_call(super(NullInputRobot, self), "mouseMoveToTarget", rectangle, x, y)

    def mouseMoveToTarget(self, *args):
        implementation = NullInputRobot.__dict__.get("mouseMoveToTarget_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullInputRobot)(*args)
        return super(NullInputRobot, self).mouseMoveToTarget(*args)
# from java.awt.Point import Point
# from java.awt.Rectangle import Rectangle
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from javax.help.HelpSet import HelpSet
# from org.allbinary.input.automation.PointFactory import PointFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


