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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(keycode="int")
    def keyPress(self, keycode):
        self.logUtil.putF("KeyCode: " + java_str(keycode), self, "keyPress")
    

    @java_hints(keycode="int")
    def keyRelease(self, keycode):
        self.logUtil.putF("KeyCode: " + java_str(keycode), self, "keyRelease")
    

    @java_hints(x="int", y="int")
    def mouseMove_j2(self, x, y):
        self.logUtil.putF("X: " + java_str(x) + " Y: " + java_str(y), self, "mouseMove")
    

    @java_hints(buttons="int")
    def mousePress(self, buttons):
        self.logUtil.putF("Buttons: " + java_str(buttons), self, "mousePress")
    

    @java_hints(buttons="int")
    def mouseRelease(self, buttons):
        self.logUtil.putF("Buttons: " + java_str(buttons), self, "mouseRelease")
    

    @java_hints(screenRect="Rectangle")
    def createScreenCapture(self, screenRect):
        return None
    

    @java_hints(ms="int")
    def delay(self, ms):
        pass
    

    def getAutoDelay(self):
        return -1
    

    @java_hints(x="int", y="int")
    def getPixelColor(self, x, y):
        return None
    

    def isAutoWaitForIdle(self):
        return False
    

    @java_hints(wheelAmt="int")
    def mouseWheel(self, wheelAmt):
        pass
    

    @java_hints(ms="int")
    def setAutoDelay(self, ms):
        pass
    

    @java_hints(isOn="bool")
    def setAutoWaitForIdle(self, isOn):
        pass
    

    def toString(self):
        return "DirectXWindowsInputRobot"

    def __str__(self):
        return self.toString()
    

    def waitForIdle(self):
        pass
    

    @java_hints(point="Point")
    def mouseMove_j1(self, point):
        java_super_call(super(NullInputRobot, self), "mouseMove", point)

    def mouseMove(self, *args):
        implementation = NullInputRobot.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullInputRobot)(*args)
        return super(NullInputRobot, self).mouseMove(*args)
    

    # throws Exception
    @java_hints(rectangle="Rectangle")
    def mouseMoveToTarget_j1(self, rectangle):
        java_super_call(super(NullInputRobot, self), "mouseMoveToTarget", rectangle)
    

    # throws Exception
    @java_hints(rectangle="Rectangle", x="int", y="int")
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


