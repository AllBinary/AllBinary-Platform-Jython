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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.motion.gesture.observer.BaseMotionGestureEventListener import BaseMotionGestureEventListener


# Java interface
@java_inherited_overloads
class MotionGestureEventListener(BaseMotionGestureEventListener):
    

    def onPressedMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onUpMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onDownMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onLeftMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onRightMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onDiagonalDownRightMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onDiagonalDownLeftMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onDiagonalUpRightMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    def onDiagonalUpLeftMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    # throws Exception
    def released(self, ev):
        raise NotImplementedError()


