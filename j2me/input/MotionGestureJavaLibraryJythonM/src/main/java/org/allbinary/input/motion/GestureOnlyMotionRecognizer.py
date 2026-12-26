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
# package org.allbinary.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.motion.MotionRecognizer import MotionRecognizer


@java_inherited_overloads
class GestureOnlyMotionRecognizer(MotionRecognizer):
    index = 0
    pointCircularPool = None
    def _java_defaults(self):
        vars(self).setdefault("motionGestureRecognizer", None)
        vars(self).setdefault("id", 0)

    def _init_fields(self):
        if "motionGestureRecognizer" not in vars(self): self.motionGestureRecognizer = None
        if "id" not in vars(self): self.id = 0
    

    def __init__(self):
        GestureOnlyMotionRecognizer._java_defaults(self)
        from ab.org.allbinary.input.motion.gesture.MotionGestureRecognizer import MotionGestureRecognizer
        super(GestureOnlyMotionRecognizer, self).__init__()
        GestureOnlyMotionRecognizer._init_fields(self)
        self.id = (setattr(GestureOnlyMotionRecognizer, "index", _jo1 + 1 if [_jo1 for _jo1 in (GestureOnlyMotionRecognizer.index,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)
        self.motionGestureRecognizer = MotionGestureRecognizer(self.id)
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processStartMotionEvent(self, x, y, deviceId, modifiers):
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        point = GestureOnlyMotionRecognizer.pointCircularPool.getNextInstance()
        point.setX(x)
        point.setY(y)
        self.motionGestureRecognizer.processPressedMotionEvent(point, deviceId, modifiers)
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processEndMotionEvent(self, x, y, deviceId, modifiers):
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        point = GestureOnlyMotionRecognizer.pointCircularPool.getNextInstance()
        point.setX(x)
        point.setY(y)
        self.motionGestureRecognizer.processReleasedMotionEvent(point, deviceId, modifiers)
    

    # throws Exception
    @java_hints(x="int", y="int", deviceId="int", modifiers="int")
    def processDraggedMotionEvent(self, x, y, deviceId, modifiers):
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        point = GestureOnlyMotionRecognizer.pointCircularPool.getNextInstance()
        point.setX(x)
        point.setY(y)
        self.motionGestureRecognizer.processDraggedMotionEvent(point, deviceId, modifiers)
# from org.allbinary.graphics.CustomGPoint import CustomGPoint
# from org.allbinary.graphics.GPointCircularPool import GPointCircularPool
# from org.allbinary.input.motion.gesture.MotionGestureRecognizer import MotionGestureRecognizer


def _GestureOnlyMotionRecognizer_pointCircularPool():
    from ab.org.allbinary.graphics.GPointCircularPool import GPointCircularPool
    return GPointCircularPool(40)

lazy_static(GestureOnlyMotionRecognizer, "pointCircularPool", _GestureOnlyMotionRecognizer_pointCircularPool)

