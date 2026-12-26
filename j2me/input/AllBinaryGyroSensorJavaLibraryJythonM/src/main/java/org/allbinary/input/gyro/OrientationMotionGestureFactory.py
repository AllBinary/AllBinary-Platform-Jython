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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OrientationMotionGestureFactory(object):
    instance = None

    def _init_fields(self):
        if "LEFT" not in vars(self): self.LEFT = None
        if "RIGHT" not in vars(self): self.RIGHT = None
        if "UP" not in vars(self): self.UP = None
        if "DOWN" not in vars(self): self.DOWN = None
        if "ROLL_LEFT" not in vars(self): self.ROLL_LEFT = None
        if "ROLL_RIGHT" not in vars(self): self.ROLL_RIGHT = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if OrientationMotionGestureFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            OrientationMotionGestureFactory.instance = OrientationMotionGestureFactory()
        return OrientationMotionGestureFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        OrientationMotionGestureFactory._init_fields(self)
        MAX = InputFactory.getInstance().MAX
        self.LEFT = MotionGestureInput((_jw if [_jw for _jw in (MAX - 20,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Left Orient")
        self.RIGHT = MotionGestureInput((_jw if [_jw for _jw in (MAX - 21,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Right Orient")
        self.UP = MotionGestureInput((_jw if [_jw for _jw in (MAX - 22,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Up Orient")
        self.DOWN = MotionGestureInput((_jw if [_jw for _jw in (MAX - 23,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Down Orient")
        self.ROLL_LEFT = MotionGestureInput((_jw if [_jw for _jw in (MAX - 24,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Roll Left")
        self.ROLL_RIGHT = MotionGestureInput((_jw if [_jw for _jw in (MAX - 25,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Roll Right")
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.logic.NullUtil import NullUtil


def _OrientationMotionGestureFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(OrientationMotionGestureFactory, "instance", _OrientationMotionGestureFactory_instance)

