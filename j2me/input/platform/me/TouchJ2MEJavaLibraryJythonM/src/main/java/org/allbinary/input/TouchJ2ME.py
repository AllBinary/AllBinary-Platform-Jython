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
# package org.allbinary.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


#TouchJ2ME
class TouchJ2ME(object):

    def _init_fields(self):
        from ab.org.allbinary.input.motion.AllMotionRecognizer import AllMotionRecognizer
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.DEVICE_ID = 0
        self.motionRecognizer = AllMotionRecognizer()
    

    def __init__(self):
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        from ab.org.allbinary.input.motion.gesture.observer.GameMotionGestureListener import GameMotionGestureListener
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureReceiveInterfaceFactory import MotionGestureReceiveInterfaceFactory
        TouchJ2ME._init_fields(self)
        motionGesturesHandler = self.motionRecognizer.getMotionGestureRecognizer().getMotionGesturesHandler()
        motionGesturesHandler.addListenerInterface(GameMotionGestureListener(MotionGestureReceiveInterfaceFactory.getInstance()))
    

    @java_hints(x="int", y="int")
    def pointerDragged(self, x, y):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.motionRecognizer.processDraggedMotionEvent(x, y, self.DEVICE_ID, 0)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "pointerDragged", e)
    

    @java_hints(x="int", y="int")
    def pointerPressed(self, x, y):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.motionRecognizer.processStartMotionEvent(x, y, self.DEVICE_ID, 0)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "pointerPressed", e)
    

    @java_hints(x="int", y="int")
    def pointerReleased(self, x, y):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.motionRecognizer.processEndMotionEvent(x, y, self.DEVICE_ID, 0)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "pointerReleased", e)
# from org.allbinary.input.motion.AllMotionRecognizer import AllMotionRecognizer
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.input.motion.gesture.observer.GameMotionGestureListener import GameMotionGestureListener
# from org.allbinary.input.motion.gesture.observer.MotionGestureReceiveInterfaceFactory import MotionGestureReceiveInterfaceFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


