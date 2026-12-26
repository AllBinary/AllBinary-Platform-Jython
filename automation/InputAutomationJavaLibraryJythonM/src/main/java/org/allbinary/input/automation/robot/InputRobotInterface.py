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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class InputRobotInterface(object):
    

    def getName(self):
        raise NotImplementedError()
    

    def getHelpSet(self):
        raise NotImplementedError()
    

    @java_hints(screenRect="Rectangle")
    def createScreenCapture(self, screenRect):
        raise NotImplementedError()
    

    @java_hints(ms="int")
    def delay(self, ms):
        raise NotImplementedError()
    

    def getAutoDelay(self):
        raise NotImplementedError()
    

    @java_hints(x="int", y="int")
    def getPixelColor(self, x, y):
        raise NotImplementedError()
    

    def isAutoWaitForIdle(self):
        raise NotImplementedError()
    

    @java_hints(keycode="int")
    def keyPress(self, keycode):
        raise NotImplementedError()
    

    @java_hints(keycode="int")
    def keyRelease(self, keycode):
        raise NotImplementedError()
    

    def getMousePoint(self):
        raise NotImplementedError()
    

    @java_hints(x="int", y="int")
    def mouseMove_j2(self, x, y):
        raise NotImplementedError()
    

    @java_hints(buttons="int")
    def mousePress(self, buttons):
        raise NotImplementedError()
    

    @java_hints(buttons="int")
    def mouseRelease(self, buttons):
        raise NotImplementedError()
    

    @java_hints(wheelAmt="int")
    def mouseWheel(self, wheelAmt):
        raise NotImplementedError()
    

    @java_hints(ms="int")
    def setAutoDelay(self, ms):
        raise NotImplementedError()
    

    @java_hints(isOn="bool")
    def setAutoWaitForIdle(self, isOn):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()
    

    def waitForIdle(self):
        raise NotImplementedError()
    

    @java_hints(point="Point")
    def mouseMove_j1(self, point):
        raise NotImplementedError()

    def mouseMove(self, *args):
        implementation = InputRobotInterface.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobotInterface)(*args)
        return super(InputRobotInterface, self).mouseMove(*args)
    

    # throws Exception
    @java_hints(rectangle="Rectangle")
    def mouseMoveToTarget_j1(self, rectangle):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(rectangle="Rectangle", x="int", y="int")
    def mouseMoveToTarget_j3(self, rectangle, x, y):
        raise NotImplementedError()

    def mouseMoveToTarget(self, *args):
        implementation = InputRobotInterface.__dict__.get("mouseMoveToTarget_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobotInterface)(*args)
        return super(InputRobotInterface, self).mouseMoveToTarget(*args)
# from java.awt.Rectangle import Rectangle
# from java.awt.Color import Color
# from java.awt.Point import Point
# from java.awt.image.BufferedImage import BufferedImage
# from javax.help.HelpSet import HelpSet


