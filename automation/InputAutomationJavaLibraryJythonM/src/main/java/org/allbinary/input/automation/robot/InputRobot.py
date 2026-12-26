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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface


class InputRobot(InputRobotInterface):
    NAME = "Java Robot"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "robot" not in vars(self): self.robot = None
    

    @java_hints(graphicsDevice="GraphicsDevice")
    def __init__(self, graphicsDevice):
        InputRobot._init_fields(self)
        self.robot = Robot(graphicsDevice)
    

    def getName(self):
        return InputRobot.NAME
    

    def getHelpSet(self):
        return None
    

    def getMousePoint(self):
        point = MouseInfo.getPointerInfo().getLocation()
        return point
    

    # throws Exception
    @java_hints(rectangle="Rectangle", x="int", y="int")
    def mouseMoveToTarget_j3(self, rectangle, x, y):
        from ab.org.allbinary.input.automation.PointHelper import PointHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        point = PointHelper.getCenterPoint(rectangle)
        self.robot.mouseMove(point.x + x, point.y + y)
        message = unicode(StringMaker().append("Moved Mouse To: x: ").appendint(int(point.x)).append(" y: ").appendint(int(point.y)).append(" in the middle of: ").append(StringUtil.getInstance().toString(rectangle)))
        self.logUtil.putF(message, self, "moveMouseToTarget")
    

    @java_hints(point="Point")
    def mouseMove_j1(self, point):
        self.mouseMove(point.x, point.y)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(x="int", y="int")
    def mouseMove_j2_1(self, x, y):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.robot.mouseMove(x, y)
        message = unicode(StringMaker().append("Moved Mouse To: x: ").appendint(x).append(" y: ").appendint(y))
        self.logUtil.putF(message, self, "moveMouse")
    

    # throws Exception
    @java_hints(rectangle="Rectangle")
    def mouseMoveToTarget_j1(self, rectangle):
        self.mouseMoveToTarget(rectangle, 0, 0)

    def mouseMoveToTarget(self, *args):
        implementation = InputRobot.__dict__.get("mouseMoveToTarget_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobot)(*args)
        return super(InputRobot, self).mouseMoveToTarget(*args)
    

    @java_hints(screenRect="Rectangle")
    def createScreenCapture(self, screenRect):
        return self.robot.createScreenCapture(screenRect)
    

    @java_hints(ms="int")
    def delay(self, ms):
        self.robot.delay(ms)
    

    def getAutoDelay(self):
        return self.robot.getAutoDelay()
    

    @java_hints(x="int", y="int")
    def getPixelColor(self, x, y):
        return self.robot.getPixelColor(x, y)
    

    def isAutoWaitForIdle(self):
        return java_predicate(self.robot, "isAutoWaitForIdle")
    

    @java_hints(keycode="int")
    def keyPress(self, keycode):
        self.robot.keyPress(keycode)
    

    @java_hints(keycode="int")
    def keyRelease(self, keycode):
        self.robot.keyRelease(keycode)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(x="int", y="int")
    def mouseMove_j2_2(self, x, y):
        self.robot.mouseMove(x, y)

    def mouseMove(self, *args):
        if len(args) == 2 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool):
            return InputRobot.__dict__["mouseMove_j2_1"].__get__(self, InputRobot)(*args)
        if len(args) == 2:
            return InputRobot.__dict__["mouseMove_j2_2"].__get__(self, InputRobot)(*args)
        implementation = InputRobot.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobot)(*args)
        return super(InputRobot, self).mouseMove(*args)
    

    @java_hints(buttons="int")
    def mousePress(self, buttons):
        self.robot.mousePress(buttons)
    

    @java_hints(buttons="int")
    def mouseRelease(self, buttons):
        self.robot.mouseRelease(buttons)
    

    @java_hints(wheelAmt="int")
    def mouseWheel(self, wheelAmt):
        self.robot.mouseWheel(wheelAmt)
    

    @java_hints(ms="int")
    def setAutoDelay(self, ms):
        self.robot.setAutoDelay(ms)
    

    @java_hints(isOn="bool")
    def setAutoWaitForIdle(self, isOn):
        self.robot.setAutoWaitForIdle(isOn)
    

    def toString(self):
        return unicode(self.robot)

    def __str__(self):
        return self.toString()
    

    def waitForIdle(self):
        self.robot.waitForIdle()
    

    def on(self):
        pass
    

    def off(self):
        pass
# from java.awt.Robot import Robot
# from java.awt.GraphicsDevice import GraphicsDevice
# from java.awt.MouseInfo import MouseInfo
# from java.awt.Point import Point
# from java.awt.Rectangle import Rectangle
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from javax.help.HelpSet import HelpSet
# from org.allbinary.input.automation.PointHelper import PointHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


