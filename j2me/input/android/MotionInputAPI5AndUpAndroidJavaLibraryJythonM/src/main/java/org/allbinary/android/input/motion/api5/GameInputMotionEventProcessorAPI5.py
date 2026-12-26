# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2009 AllBinary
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
# package org.allbinary.android.input.motion.api5

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.input.motion.BaseGameInputMotionEventProcessor import BaseGameInputMotionEventProcessor


@java_inherited_overloads
class GameInputMotionEventProcessorAPI5(BaseGameInputMotionEventProcessor):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("displayInfo", None)
        vars(self).setdefault("motionRecognizerArray", None)
        vars(self).setdefault("TOTAL_MINUS_ONE", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.displayInfo = DisplayInfoSingleton.getInstance()
        if "motionRecognizerArray" not in vars(self): self.motionRecognizerArray = None
        if "TOTAL_MINUS_ONE" not in vars(self): self.TOTAL_MINUS_ONE = 0
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GameInputMotionEventProcessorAPI5.instance is NullUtil.getInstance().NULL_OBJECT:
            GameInputMotionEventProcessorAPI5.instance = GameInputMotionEventProcessorAPI5()
        return GameInputMotionEventProcessorAPI5.instance
    

    def __init__(self):
        GameInputMotionEventProcessorAPI5._java_defaults(self)
        from ab.org.allbinary.android.input.motion.api5.GameInputMotionInfoAPI5 import GameInputMotionInfoAPI5
        from ab.org.allbinary.input.motion.AllMotionRecognizer import AllMotionRecognizer
        super(GameInputMotionEventProcessorAPI5, self).__init__()
        GameInputMotionEventProcessorAPI5._init_fields(self)
        size = GameInputMotionInfoAPI5.getInstance().MAX_POINTERS
        self.motionRecognizerArray = [None] * (size)
        self.TOTAL_MINUS_ONE = size
        for index in range(0, size):
            self.motionRecognizerArray.__setitem__(index, AllMotionRecognizer())
    

    @java_hints(pointerId="int")
    def isValid(self, pointerId):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        if pointerId > self.TOTAL_MINUS_ONE:
            message = "Log that the pointer Ids are not what would be expected or Android has more than what I set my stuff to support pointerId: "
            ForcedLogUtil.log((message if message is not None else "null") + unicode(pointerId), self)
            return False
        else:
            return True
    

    @java_hints(motionEvent="MotionEvent")
    def process(self, motionEvent):
        from ab.android.view.MotionEvent import MotionEvent
        from ab.org.allbinary.graphics.displayable.ScalableListener import ScalableListener
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        try:
            action = motionEvent.getAction()
            total = len(self.motionRecognizerArray)
            if total > motionEvent.getPointerCount():
                total = motionEvent.getPointerCount()
            else:
                message = "Log that Android has more pointers than I have expected so increase it motionEvent.getPointerCount(): "
                ForcedLogUtil.log((message if message is not None else "null") + java_str(motionEvent.getPointerCount()), self)
            totalMinusOne = (_jw if [_jw for _jw in (total - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if action == MotionEvent.ACTION_DOWN:
                for pointerIndex in range(totalMinusOne, 0 - 1, -1):
                    pointerId = motionEvent.getPointerId(pointerIndex)
                    if self.isValid(pointerId):
                        scalableListener = self.displayInfo.getScalableListener()
                        x = int((java_divide((motionEvent.getX(pointerIndex) - self.displayInfo.getLeft()), scalableListener.getRatio(self.displayInfo.getRatio()))))
                        y = int((java_divide((motionEvent.getY(pointerIndex) - self.displayInfo.getTop()), scalableListener.getRatio(self.displayInfo.getRatio()))))
                        self.motionRecognizerArray[pointerId].processStartMotionEvent(x, y, motionEvent.getDeviceId(), 0)
            elif action == MotionEvent.ACTION_UP or action == MotionEvent.ACTION_CANCEL:
                for pointerIndex in range(totalMinusOne, 0 - 1, -1):
                    pointerId = motionEvent.getPointerId(pointerIndex)
                    if self.isValid(pointerId):
                        scalableListener = self.displayInfo.getScalableListener()
                        x = int((java_divide((motionEvent.getX(pointerIndex) - self.displayInfo.getLeft()), scalableListener.getRatio(self.displayInfo.getRatio()))))
                        y = int((java_divide((motionEvent.getY(pointerIndex) - self.displayInfo.getTop()), scalableListener.getRatio(self.displayInfo.getRatio()))))
                        self.motionRecognizerArray[pointerId].processEndMotionEvent(x, y, motionEvent.getDeviceId(), 0)
            elif action == MotionEvent.ACTION_MOVE:
                for pointerIndex in range(totalMinusOne, 0 - 1, -1):
                    pointerId = motionEvent.getPointerId(pointerIndex)
                    if self.isValid(pointerId):
                        scalableListener = self.displayInfo.getScalableListener()
                        x = int((java_divide((motionEvent.getX(pointerIndex) - self.displayInfo.getLeft()), scalableListener.getRatio(self.displayInfo.getRatio()))))
                        y = int((java_divide((motionEvent.getY(pointerIndex) - self.displayInfo.getTop()), scalableListener.getRatio(self.displayInfo.getRatio()))))
                        self.motionRecognizerArray[pointerId].processDraggedMotionEvent(x, y, motionEvent.getDeviceId(), 0)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
# from android.view.MotionEvent import MotionEvent
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.displayable.ScalableListener import ScalableListener
# from org.allbinary.input.motion.AllMotionRecognizer import AllMotionRecognizer
# from org.allbinary.input.motion.MotionRecognizer import MotionRecognizer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _GameInputMotionEventProcessorAPI5_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GameInputMotionEventProcessorAPI5, "instance", _GameInputMotionEventProcessorAPI5_instance)

