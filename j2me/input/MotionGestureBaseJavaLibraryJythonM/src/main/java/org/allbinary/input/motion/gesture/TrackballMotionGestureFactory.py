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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TrackballMotionGestureFactory(object):
    instance = None

    def _init_fields(self):
        if "LEFT" not in vars(self): self.LEFT = None
        if "RIGHT" not in vars(self): self.RIGHT = None
        if "UP" not in vars(self): self.UP = None
        if "DOWN" not in vars(self): self.DOWN = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if TrackballMotionGestureFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            TrackballMotionGestureFactory.instance = TrackballMotionGestureFactory()
        return TrackballMotionGestureFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        TrackballMotionGestureFactory._init_fields(self)
        MAX = InputFactory.getInstance().MAX
        self.LEFT = MotionGestureInput((_jw if [_jw for _jw in (MAX - 26,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "L Trackball")
        self.RIGHT = MotionGestureInput((_jw if [_jw for _jw in (MAX - 27,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "R Trackball")
        self.UP = MotionGestureInput((_jw if [_jw for _jw in (MAX - 28,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Up Trackball")
        self.DOWN = MotionGestureInput((_jw if [_jw for _jw in (MAX - 29,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "D Trackball")
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.logic.NullUtil import NullUtil


def _TrackballMotionGestureFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(TrackballMotionGestureFactory, "instance", _TrackballMotionGestureFactory_instance)

