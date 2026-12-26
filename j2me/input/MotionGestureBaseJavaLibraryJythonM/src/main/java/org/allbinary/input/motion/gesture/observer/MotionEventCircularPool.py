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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class MotionEventCircularPool(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool
        self.MIN = TouchMotionGestureFactory.getInstance().LAST_MOTION.getId()
        self.eventPool = AllBinaryEventCircularPool((((((InputFactory.getInstance().MAX - 1) - self.MIN) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @staticmethod
    @java_hints(id="int")
    def createPool(id):
        return MotionEventCircularPool(id)
    

    @java_hints(id="int")
    def __init__(self, id):
        from ab.org.allbinary.input.motion.gesture.observer.MotionEventFactory import MotionEventFactory
        MotionEventCircularPool._init_fields(self)
        self.eventPool.initAllBinaryEventCircularPool(MotionEventFactory(self.eventPool, id))
    

    # throws Exception
    @java_hints(motionGestureInput="MotionGestureInput")
    def getInstance(self, motionGestureInput):
        with self._lock:
            return MotionEventCircularPool.__dict__["_getInstance_unlocked"].__get__(self, MotionEventCircularPool)(motionGestureInput)

    @java_hints(motionGestureInput="MotionGestureInput")
    def _getInstance_unlocked(self, motionGestureInput):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        return self.eventPool.getInstance(motionGestureInput.getId() - self.MIN)
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool


