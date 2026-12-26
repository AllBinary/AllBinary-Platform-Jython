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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MirrorMotionGestureEventUtil(object):
    instance = None

    def _init_fields(self):
        if "motionEventCircularPool" not in vars(self): self.motionEventCircularPool = None
    

    def __init__(self):
        from ab.org.allbinary.input.motion.gesture.observer.MotionEventCircularPool import MotionEventCircularPool
        MirrorMotionGestureEventUtil._init_fields(self)
        self.motionEventCircularPool = MotionEventCircularPool.createPool(2147483647)
    

    # throws Exception
    @java_hints(motionGestureEvent="MotionGestureEvent", halfWidth="int")
    def mirrorVerticle(self, motionGestureEvent, halfWidth):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        event = self.motionEventCircularPool.getInstance(motionGestureEvent.getMotionGesture())
        previousNewX = self.getNewX(motionGestureEvent.getPreviousPoint().getX(), halfWidth)
        currentNewX = self.getNewX(motionGestureEvent.getCurrentPoint().getX(), halfWidth)
        pointFactory = PointFactory.getInstance()
        mirroredPreviousPoint = pointFactory.createXY(previousNewX, motionGestureEvent.getPreviousPoint().getY())
        mirroredCurrentPoint = pointFactory.createXY(currentNewX, motionGestureEvent.getCurrentPoint().getY())
        event.setPreviousPoint(mirroredPreviousPoint)
        event.setCurrentPoint(mirroredCurrentPoint)
        return event
    

    @java_hints(x="int", halfWidth="int")
    def getNewX(self, x, halfWidth):
        newX = 0
        if x > halfWidth:
            newX = (_jw if [_jw for _jw in (halfWidth - (x - halfWidth),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        else:
            newX = (_jw if [_jw for _jw in (halfWidth + (halfWidth - x),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return newX
    

    @staticmethod
    def getInstance():
        return MirrorMotionGestureEventUtil.instance
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.input.motion.gesture.observer.MotionEventCircularPool import MotionEventCircularPool
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent


def _MirrorMotionGestureEventUtil_instance():
    return MirrorMotionGestureEventUtil()

lazy_static(MirrorMotionGestureEventUtil, "instance", _MirrorMotionGestureEventUtil_instance)

