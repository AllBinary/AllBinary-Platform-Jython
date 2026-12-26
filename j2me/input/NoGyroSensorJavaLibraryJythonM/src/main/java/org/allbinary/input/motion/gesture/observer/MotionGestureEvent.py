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
# package org.allbinary.input.motion.gesture.observer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class MotionGestureEvent(AllBinaryEventObject):
    PREVIOUS = " Previous: "
    HASHCODE = " hashcode: "
    def _java_defaults(self):
        vars(self).setdefault("motionGesture", None)
        vars(self).setdefault("id", 0)
        vars(self).setdefault("previousPoint", None)
        vars(self).setdefault("currentPoint", None)
        vars(self).setdefault("commonLabels", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.motionGesture = TouchMotionGestureFactory.getInstance().NO_MOTION
        if "id" not in vars(self): self.id = 0
        self.previousPoint = PointFactory.getInstance().ZERO_ZERO
        self.currentPoint = PointFactory.getInstance().ZERO_ZERO
        self.commonLabels = CommonLabels.getInstance()
    

    @java_hints(source="object", id="int", motionGesture="MotionGestureInput")
    def __init__(self, source, id, motionGesture):
        MotionGestureEvent._java_defaults(self)
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        super(MotionGestureEvent, self).__init__(source)
        MotionGestureEvent._init_fields(self)
        self.id = id
        self.setMotionGesture(motionGesture)
    

    def getMotionGesture(self):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        return self.motionGesture
    

    @java_hints(motionGesture="MotionGestureInput")
    def setMotionGesture(self, motionGesture):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        self.motionGesture = motionGesture
    

    def getPreviousPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.previousPoint
    

    @java_hints(previousPoint="GPoint")
    def setPreviousPoint(self, previousPoint):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.previousPoint = previousPoint
    

    def getCurrentPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.currentPoint
    

    @java_hints(currentPoint="GPoint")
    def setCurrentPoint(self, currentPoint):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.currentPoint = currentPoint
    

    def toString(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringUtil = StringUtil.getInstance()
        stringBuffer.append(stringUtil.toString(self.motionGesture))
        stringBuffer.append(self.commonLabels.CURRENT)
        stringBuffer.append(stringUtil.toString(self.currentPoint))
        stringBuffer.append(MotionGestureEvent.PREVIOUS)
        stringBuffer.append(stringUtil.toString(self.previousPoint))
        stringBuffer.append(MotionGestureEvent.HASHCODE)
        stringBuffer.appendint(int(TsUtil.getInstance().hashCode(self)))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getId(self):
        return self.id
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels


