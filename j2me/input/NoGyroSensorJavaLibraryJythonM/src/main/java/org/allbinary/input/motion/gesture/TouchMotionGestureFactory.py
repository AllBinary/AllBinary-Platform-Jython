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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchMotionGestureFactory(object):
    instance = None

    def _init_fields(self):
        if "LEFT" not in vars(self): self.LEFT = None
        if "RIGHT" not in vars(self): self.RIGHT = None
        if "UP" not in vars(self): self.UP = None
        if "DOWN" not in vars(self): self.DOWN = None
        if "PRESSED" not in vars(self): self.PRESSED = None
        if "RELEASED" not in vars(self): self.RELEASED = None
        if "DIAGONAL_DOWN_RIGHT" not in vars(self): self.DIAGONAL_DOWN_RIGHT = None
        if "DIAGONAL_DOWN_LEFT" not in vars(self): self.DIAGONAL_DOWN_LEFT = None
        if "DIAGONAL_UP_RIGHT" not in vars(self): self.DIAGONAL_UP_RIGHT = None
        if "DIAGONAL_UP_LEFT" not in vars(self): self.DIAGONAL_UP_LEFT = None
        if "SCROLL_UP" not in vars(self): self.SCROLL_UP = None
        if "SCROLL_DOWN" not in vars(self): self.SCROLL_DOWN = None
        if "NO_MOTION" not in vars(self): self.NO_MOTION = None
        if "LAST_MOTION" not in vars(self): self.LAST_MOTION = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if TouchMotionGestureFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            TouchMotionGestureFactory.instance = TouchMotionGestureFactory()
        return TouchMotionGestureFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        TouchMotionGestureFactory._init_fields(self)
        MAX = InputFactory.getInstance().MAX
        self.LEFT = MotionGestureInput(MAX - 3, "Left Touch")
        self.RIGHT = MotionGestureInput(MAX - 4, "Right Touch")
        self.UP = MotionGestureInput(MAX - 5, "Up Touch")
        self.DOWN = MotionGestureInput(MAX - 6, "Down Touch")
        self.PRESSED = MotionGestureInput(MAX - 7, "Screen Press")
        self.RELEASED = MotionGestureInput(MAX - 8, "Released")
        self.DIAGONAL_DOWN_RIGHT = MotionGestureInput(MAX - 9, "Diagonal Dn R")
        self.DIAGONAL_DOWN_LEFT = MotionGestureInput(MAX - 10, "Diagonal Dn L")
        self.DIAGONAL_UP_RIGHT = MotionGestureInput(MAX - 11, "Diagonal Up R")
        self.DIAGONAL_UP_LEFT = MotionGestureInput(MAX - 12, "Diagonal Up L")
        self.SCROLL_UP = MotionGestureInput(MAX - 13, "Scroll Up")
        self.SCROLL_DOWN = MotionGestureInput(MAX - 14, "Scroll Down")
        self.NO_MOTION = MotionGestureInput(MAX - 2, "No Motion")
        self.LAST_MOTION = MotionGestureInput(MAX - 19, "Last Motion")
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.logic.NullUtil import NullUtil


def _TouchMotionGestureFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(TouchMotionGestureFactory, "instance", _TouchMotionGestureFactory_instance)

