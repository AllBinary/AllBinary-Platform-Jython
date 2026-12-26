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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class TouchButtonRecognizer(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
        from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        self.logUtil = LogUtil.getInstance()
        self.rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        self.upGameKeyEventHandler = UpGameKeyEventHandler.getInstance()
        self.downGameKeyEventHandler = DownGameKeyEventHandler.getInstance()
        self.lastPressedTouchButtonInput = BasicTouchInputFactory.getInstance().NONE
        self.currentlyPressedTouchButtonSingleton = CurrentlyPressedTouchButtonSingleton.getInstance()
        if "releaseHelper" not in vars(self): self.releaseHelper = None
    

    def __init__(self):
        from ab.org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
        from ab.org.allbinary.input.motion.button.ReleaseHelper import ReleaseHelper
        from ab.org.allbinary.input.motion.button.MultitouchReleaseHelper import MultitouchReleaseHelper
        TouchButtonRecognizer._init_fields(self)
        if java_predicate(TouchScreenFactory.getInstance(), "isMultiTouch"):
            self.releaseHelper = MultitouchReleaseHelper(self)
        else:
            self.releaseHelper = ReleaseHelper(self)
    

    # throws Exception
    @java_hints(touchButtonInput="TouchButtonInput", deviceId="int")
    def processRelease(self, touchButtonInput, deviceId):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.releaseHelper.release(touchButtonInput, deviceId)
        gameKeyEvent = touchButtonInput.getGameKeyEvent()
        self.upGameKeyEventHandler.fireEvent(gameKeyEvent)
        self.upGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
        self.currentlyPressedTouchButtonSingleton.remove(touchButtonInput)
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int")
    def releaseTouchButtonInput(self, x, y, deviceId):
        with self._lock:
            return TouchButtonRecognizer.__dict__["_releaseTouchButtonInput_unlocked"].__get__(self, TouchButtonRecognizer)(x, y, deviceId)

    @java_hints(x="int", y="int", deviceId="int")
    def _releaseTouchButtonInput_unlocked(self, x, y, deviceId):
        from ab.org.allbinary.input.motion.button.TouchButtonFactory import TouchButtonFactory
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        touchButtonInput = self.lastPressedTouchButtonInput
        if self.currentlyPressedTouchButtonSingleton.contains(touchButtonInput):
            self.lastPressedTouchButtonInput = BasicTouchInputFactory.getInstance().NONE
            self.processRelease(touchButtonInput, deviceId)
            return True
        else:
            list_ = TouchButtonFactory.getInstance().getList()
            rectangle = None
            point = None
            touchButton = None
            for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                touchButton = list_.objectArray[index]
                rectangle = touchButton.getRectangle()
                point = rectangle.getPoint()
                if self.rectangleCollisionUtil.isInside(point.getX(), point.getY(), rectangle.getMaxX(), rectangle.getMaxY(), x, y):
                    touchButtonInput = touchButton.getTouchButtonInput()
                    self.processRelease(touchButtonInput, deviceId)
                    return True
        return False
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int")
    def pressTouchButtonInput(self, x, y, deviceId):
        with self._lock:
            return TouchButtonRecognizer.__dict__["_pressTouchButtonInput_unlocked"].__get__(self, TouchButtonRecognizer)(x, y, deviceId)

    @java_hints(x="int", y="int", deviceId="int")
    def _pressTouchButtonInput_unlocked(self, x, y, deviceId):
        from ab.org.allbinary.input.motion.button.TouchButtonFactory import TouchButtonFactory
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = TouchButtonFactory.getInstance().getList()
        rectangle = None
        point = None
        touchButton = None
        touchButtonInput = None
        gameKeyEvent = None
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            touchButton = list_.objectArray[index]
            rectangle = touchButton.getRectangle()
            point = rectangle.getPoint()
            if self.rectangleCollisionUtil.isInside(point.getX(), point.getY(), rectangle.getMaxX(), rectangle.getMaxY(), x, y):
                touchButtonInput = touchButton.getTouchButtonInput()
                if not (self.currentlyPressedTouchButtonSingleton.contains(touchButtonInput)):
                    self.releaseHelper.release(touchButtonInput, deviceId)
                    self.lastPressedTouchButtonInput = touchButtonInput
                    self.currentlyPressedTouchButtonSingleton.add(touchButtonInput)
                    gameKeyEvent = touchButtonInput.getGameKeyEvent()
                    self.downGameKeyEventHandler.fireEvent(gameKeyEvent)
                    self.downGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
                return True
        return False
# from org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
from ab.org.allbinary.input.motion.button.CurrentlyPressedTouchButtonSingleton import CurrentlyPressedTouchButtonSingleton


