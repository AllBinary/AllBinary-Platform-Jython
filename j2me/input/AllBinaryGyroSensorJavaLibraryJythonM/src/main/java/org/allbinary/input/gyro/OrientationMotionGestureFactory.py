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
        if OrientationMotionGestureFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            OrientationMotionGestureFactory.instance = OrientationMotionGestureFactory()
        return OrientationMotionGestureFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        OrientationMotionGestureFactory._init_fields(self)
        MAX = InputFactory.getInstance().MAX
        self.LEFT = MotionGestureInput(MAX - 20, "Left Orient")
        self.RIGHT = MotionGestureInput(MAX - 21, "Right Orient")
        self.UP = MotionGestureInput(MAX - 22, "Up Orient")
        self.DOWN = MotionGestureInput(MAX - 23, "Down Orient")
        self.ROLL_LEFT = MotionGestureInput(MAX - 24, "Roll Left")
        self.ROLL_RIGHT = MotionGestureInput(MAX - 25, "Roll Right")
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.logic.NullUtil import NullUtil


def _OrientationMotionGestureFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(OrientationMotionGestureFactory, "instance", _OrientationMotionGestureFactory_instance)

