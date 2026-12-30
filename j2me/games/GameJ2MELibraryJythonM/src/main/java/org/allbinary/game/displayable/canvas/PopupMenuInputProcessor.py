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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.displayable.canvas.BasicMenuInputProcessor import BasicMenuInputProcessor


@java_inherited_overloads
class PopupMenuInputProcessor(BasicMenuInputProcessor):
    def _java_defaults(self):
        vars(self).setdefault("rectangleCollisionUtil", None)
        vars(self).setdefault("CLICK_DELAY", 0)
        vars(self).setdefault("clickTimeHelper", None)
        vars(self).setdefault("rectangle", None)

    def _init_fields(self):
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        self.CLICK_DELAY = 120
        self.clickTimeHelper = TimeDelayHelper(self.CLICK_DELAY)
        if "rectangle" not in vars(self): self.rectangle = None
    

    @java_hints(gameKeyEventList="BasicArrayList", playerInputId="int", gameCanvas="MyCanvas", rectangle="Rectangle")
    def __init__(self, gameKeyEventList, playerInputId, gameCanvas, rectangle):
        PopupMenuInputProcessor._java_defaults(self)
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(PopupMenuInputProcessor, self).__init__(gameKeyEventList, playerInputId, gameCanvas)
        PopupMenuInputProcessor._init_fields(self)
        self.rectangle = rectangle
    

    @java_hints(rectangle="Rectangle")
    def init(self, rectangle):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        self.rectangle = rectangle
    

    # throws Exception
    @java_hints(key="int")
    def processInput(self, key):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        if key == Canvas.KEY_STAR:
            gameCanvas = self.getCanvas()
            gameCanvas.toggleMenu()
            return 1
        return 0
    

    # throws Exception
    def processInputList(self):
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            motionInputsIndex = self.processMotionInputs()
            list_ = self.getGameKeyEventList()
            size = list_.size()
            key = 0
            gameKeyEvent = None
            for index in range(0, size):
                gameKeyEvent = list_.objectArray[index]
                if gameKeyEvent is not None:
                    key = gameKeyEvent.getKey()
                    if self.processInput(key) == 1:
                        break
            self.clear()
            if size > 0 or motionInputsIndex >= 0:
                return 1
            else:
                return -1
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, GameInputStrings.getInstance().PROCESS_INPUT, e)
            return -1
    

    # throws Exception
    def processMotionInputs(self):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        lastIndex = (_jw if [_jw for _jw in (self.motionGestureEventList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if lastIndex >= 0:
            motionGestureEvent = self.motionGestureEventList.objectArray[lastIndex]
            self.processMotionInput(motionGestureEvent)
        self.motionGestureEventList.clear()
        return lastIndex
    

    # throws Exception
    @java_hints(motionGestureEvent="MotionGestureEvent")
    def processMotionInput(self, motionGestureEvent):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        if motionGestureEvent is None:
            self.logUtil.putF("Exception: Bug", self, self.gameInputStrings.PROCESS_MOTION_INPUT)
            return
        touchMotionGestureFactory = TouchMotionGestureFactory.getInstance()
        motionGestureInput = motionGestureEvent.getMotionGesture()
        if motionGestureInput is touchMotionGestureFactory.RELEASED:
            point = motionGestureEvent.getCurrentPoint()
            rectPoint = self.rectangle.getPoint()
            if self.rectangleCollisionUtil.isInside(rectPoint.getX(), rectPoint.getY(), self.rectangle.getMaxX() + 20, self.rectangle.getMaxY(), point.getX(), point.getY()):
                if java_predicate(self.clickTimeHelper, "isTimeTNT"):
                    gameCanvas = self.getCanvas()
                    gameCanvas.toggleMenu()
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList


