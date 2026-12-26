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
from ab.org.allbinary.input.motion.gesture.observer.BaseMotionGestureEventListener import BaseMotionGestureEventListener


# Java interface
@java_inherited_overloads
class MotionGestureEventListener(BaseMotionGestureEventListener):
    

    @java_hints(ev="MotionGestureEvent")
    def onPressedMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onUpMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onDownMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onLeftMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onRightMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalDownRightMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalDownLeftMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalUpRightMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalUpLeftMotionGestureEvent(self, ev):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(ev="MotionGestureEvent")
    def released(self, ev):
        raise NotImplementedError()


