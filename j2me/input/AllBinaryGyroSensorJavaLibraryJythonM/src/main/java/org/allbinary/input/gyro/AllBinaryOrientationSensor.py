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
# package org.allbinary.input.gyro

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.AllBinarySensor import AllBinarySensor


@java_inherited_overloads
class AllBinaryOrientationSensor(AllBinarySensor):
    NULL_ALLBINARY_ORIENTATION_SENSOR = None
    def _java_defaults(self):
        vars(self).setdefault("sensorDataFloatArray", None)
        vars(self).setdefault("listener", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.motion.action.NoCompleteMotionGestureInputEventListener import NoCompleteMotionGestureInputEventListener
        from ab.org.allbinary.logic.math.PrimitiveFloatUtil import PrimitiveFloatUtil
        self.sensorDataFloatArray = PrimitiveFloatUtil.getArrayInstance()
        self.listener = NoCompleteMotionGestureInputEventListener.getInstance()
    

    @java_hints(completeMotionGestureInputEventListenerInterface="CompleteMotionGestureInputEventListenerInterface")
    def setCompleteMotionGestureInputEventListener(self, completeMotionGestureInputEventListenerInterface):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEventListenerInterface import CompleteMotionGestureInputEventListenerInterface
        self.listener = completeMotionGestureInputEventListenerInterface
    

    def __init__(self):
        AllBinaryOrientationSensor._java_defaults(self)
        super(AllBinaryOrientationSensor, self).__init__()
        AllBinaryOrientationSensor._init_fields(self)
    

    # throws Exception
    def getOrientation(self):
        from ab.org.allbinary.logic.math.Orientation import Orientation
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
# from org.allbinary.game.input.CompleteMotionGestureInputEventListenerInterface import CompleteMotionGestureInputEventListenerInterface
# from org.allbinary.game.input.motion.action.NoCompleteMotionGestureInputEventListener import NoCompleteMotionGestureInputEventListener
# from org.allbinary.logic.math.Orientation import Orientation
# from org.allbinary.logic.math.PrimitiveFloatUtil import PrimitiveFloatUtil


def _AllBinaryOrientationSensor_NULL_ALLBINARY_ORIENTATION_SENSOR():
    return AllBinaryOrientationSensor()

lazy_static(AllBinaryOrientationSensor, "NULL_ALLBINARY_ORIENTATION_SENSOR", _AllBinaryOrientationSensor_NULL_ALLBINARY_ORIENTATION_SENSOR)

