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
# package org.allbinary.input.motion.gesture

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class MotionGestureRecognizer(object):

    def _init_fields(self):
        from ab.org.allbinary.graphics.Line import Line
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.math.J2SEMath import J2SEMath
        self.logUtil = LogUtil.getInstance()
        self.j2seMath = J2SEMath.getInstance()
        self.origin = PointFactory.getInstance().ZERO_ZERO
        self.previous = self.origin
        self.intermediate = self.origin
        self.line = Line(self.origin, self.origin)
        if "motionGesturesHandler" not in vars(self): self.motionGesturesHandler = None
        if "movedMotionGesturesHandler" not in vars(self): self.movedMotionGesturesHandler = None
        if "scrolledMotionGesturesHandler" not in vars(self): self.scrolledMotionGesturesHandler = None
        if "motionEventCircularPool" not in vars(self): self.motionEventCircularPool = None
    

    @java_hints(id="int")
    def __init__(self, id):
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        from ab.org.allbinary.input.motion.gesture.observer.MotionEventCircularPool import MotionEventCircularPool
        from ab.org.allbinary.input.motion.gesture.observer.MovedMotionGesturesHandler import MovedMotionGesturesHandler
        from ab.org.allbinary.input.motion.gesture.observer.ScrolledMotionGesturesHandler import ScrolledMotionGesturesHandler
        from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        MotionGestureRecognizer._init_fields(self)
        self.motionEventCircularPool = MotionEventCircularPool.createPool(id)
        motionGesturesHandler = BasicEventHandler()
        movedMotionGesturesHandler = motionGesturesHandler
        scrolledMotionGesturesHandler = motionGesturesHandler
        try:
            motionGesturesHandler = BasicMotionGesturesHandler.getInstance()
            movedMotionGesturesHandler = MovedMotionGesturesHandler.getInstance()
            scrolledMotionGesturesHandler = ScrolledMotionGesturesHandler.getInstance()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
        self.motionGesturesHandler = motionGesturesHandler
        self.movedMotionGesturesHandler = movedMotionGesturesHandler
        self.scrolledMotionGesturesHandler = scrolledMotionGesturesHandler
    

    # throws Exception
    @java_hints(current="GPoint", deviceId="int", button="int")
    def processPressedMotionEvent(self, current, deviceId, button):
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        self.intermediate = self.origin
        self.previous = self.origin
        event = self.motionEventCircularPool.getInstance(TouchMotionGestureFactory.getInstance().PRESSED)
        event.setPreviousPoint(self.previous)
        event.setCurrentPoint(current)
        self.motionGesturesHandler.fireEvent(event)
        return True
    

    # throws Exception
    @java_hints(current="GPoint", deviceId="int", button="int")
    def processReleasedMotionEvent(self, current, deviceId, button):
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        event = self.motionEventCircularPool.getInstance(TouchMotionGestureFactory.getInstance().RELEASED)
        event.setPreviousPoint(self.previous)
        event.setCurrentPoint(current)
        self.motionGesturesHandler.fireEvent(event)
        return True
    

    # throws Exception
    @java_hints(current="GPoint", deviceId="int", buttonMask="int")
    def processDraggedMotionEvent(self, current, deviceId, buttonMask):
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.configuration.MotionGestureConfiguration import MotionGestureConfiguration
        from ab.org.allbinary.input.motion.gesture.configuration.MotionGestureConfigurationFactory import MotionGestureConfigurationFactory
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        if self.previous is self.origin or self.intermediate is self.origin:
            self.previous = current
            self.intermediate = current
            return
        self.line.setP1(self.previous)
        self.line.setP2(current)
        minimumMotionGesture = MotionGestureConfigurationFactory.getInstance().getMinimumMotionGesture()
        if self.j2seMath.abs(float(self.line.getDeltaX())) < minimumMotionGesture and self.j2seMath.abs(float(self.line.getDeltaY())) < minimumMotionGesture:
            self.intermediate = current
            return
        gradient = self.line.getGradient()
        absGradient = float(self.j2seMath.abs(gradient))
        conf = MotionGestureConfigurationFactory.getInstance()
        touchMotionGestureFactory = TouchMotionGestureFactory.getInstance()
        newMotionGesture = touchMotionGestureFactory.NO_MOTION
        diagonalToleranceHigher = 12.0
        diagonalToleranceLower = 12.0
        if java_predicate(conf, "isDiagonalMotionGestureAllowed"):
            diagonalToleranceHigher = float((90 - conf.getDiagonalTolerance()))
            diagonalToleranceLower = float(conf.getDiagonalTolerance())
        if absGradient > math.tan(math.radians(diagonalToleranceHigher)):
            if self.line.getDeltaY() > 0:
                newMotionGesture = touchMotionGestureFactory.UP
            else:
                newMotionGesture = touchMotionGestureFactory.DOWN
        else:
            if absGradient < math.tan(math.radians(diagonalToleranceLower)):
                if self.line.getDeltaX() > 0:
                    newMotionGesture = touchMotionGestureFactory.LEFT
                else:
                    newMotionGesture = touchMotionGestureFactory.RIGHT
            else:
                if gradient > 0.0:
                    if self.line.getDeltaX() > 0:
                        newMotionGesture = touchMotionGestureFactory.DIAGONAL_UP_LEFT
                    else:
                        newMotionGesture = touchMotionGestureFactory.DIAGONAL_DOWN_RIGHT
                else:
                    if self.line.getDeltaX() > 0:
                        newMotionGesture = touchMotionGestureFactory.DIAGONAL_DOWN_LEFT
                    else:
                        newMotionGesture = touchMotionGestureFactory.DIAGONAL_UP_RIGHT
        self.previous = current
        self.intermediate = current
        event = self.motionEventCircularPool.getInstance(newMotionGesture)
        event.setPreviousPoint(self.previous)
        event.setCurrentPoint(current)
        self.motionGesturesHandler.fireEvent(event)
        return
    

    # throws Exception
    @java_hints(current="GPoint", deviceId="int", button="int")
    def processMovedMotionEvent(self, current, deviceId, button):
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        event = self.motionEventCircularPool.getInstance(TouchMotionGestureFactory.getInstance().NO_MOTION)
        event.setPreviousPoint(self.previous)
        event.setCurrentPoint(current)
        self.movedMotionGesturesHandler.fireEvent(event)
        return True
    

    # throws Exception
    @java_hints(current="GPoint", deviceId="int", button="int")
    def processScrolledMotionEvent(self, current, deviceId, button):
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        touchMotionGestureFactory = TouchMotionGestureFactory.getInstance()
        newMotionGesture = touchMotionGestureFactory.NO_MOTION
        if button > 0:
            newMotionGesture = touchMotionGestureFactory.SCROLL_UP
        elif button < 0:
            newMotionGesture = touchMotionGestureFactory.SCROLL_DOWN
        event = self.motionEventCircularPool.getInstance(newMotionGesture)
        event.setPreviousPoint(self.previous)
        event.setCurrentPoint(current)
        self.scrolledMotionGesturesHandler.fireEvent(event)
        return True
    

    def getMotionGesturesHandler(self):
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        return self.motionGesturesHandler
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Line import Line
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.input.motion.gesture.configuration.MotionGestureConfiguration import MotionGestureConfiguration
# from org.allbinary.input.motion.gesture.configuration.MotionGestureConfigurationFactory import MotionGestureConfigurationFactory
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.input.motion.gesture.observer.MotionEventCircularPool import MotionEventCircularPool
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.input.motion.gesture.observer.MovedMotionGesturesHandler import MovedMotionGesturesHandler
# from org.allbinary.input.motion.gesture.observer.ScrolledMotionGesturesHandler import ScrolledMotionGesturesHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.J2SEMath import J2SEMath
# from org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler
# from org.allbinary.string.CommonStrings import CommonStrings


