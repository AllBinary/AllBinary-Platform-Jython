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



# Java interface
class InputRobotInterface(object):
    

    def getName(self):
        raise NotImplementedError()
    

    def getHelpSet(self):
        raise NotImplementedError()
    

    def createScreenCapture(self, screenRect):
        raise NotImplementedError()
    

    def delay(self, ms):
        raise NotImplementedError()
    

    def getAutoDelay(self):
        raise NotImplementedError()
    

    def getPixelColor(self, x, y):
        raise NotImplementedError()
    

    def isAutoWaitForIdle(self):
        raise NotImplementedError()
    

    def keyPress(self, keycode):
        raise NotImplementedError()
    

    def keyRelease(self, keycode):
        raise NotImplementedError()
    

    def getMousePoint(self):
        raise NotImplementedError()
    

    def mouseMove_j2(self, x, y):
        raise NotImplementedError()
    

    def mousePress(self, buttons):
        raise NotImplementedError()
    

    def mouseRelease(self, buttons):
        raise NotImplementedError()
    

    def mouseWheel(self, wheelAmt):
        raise NotImplementedError()
    

    def setAutoDelay(self, ms):
        raise NotImplementedError()
    

    def setAutoWaitForIdle(self, isOn):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()
    

    def waitForIdle(self):
        raise NotImplementedError()
    

    def mouseMove_j1(self, point):
        raise NotImplementedError()

    def mouseMove(self, *args):
        implementation = InputRobotInterface.__dict__.get("mouseMove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobotInterface)(*args)
        return super(InputRobotInterface, self).mouseMove(*args)
    

    # throws Exception
    def mouseMoveToTarget_j1(self, rectangle):
        raise NotImplementedError()
    

    # throws Exception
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


