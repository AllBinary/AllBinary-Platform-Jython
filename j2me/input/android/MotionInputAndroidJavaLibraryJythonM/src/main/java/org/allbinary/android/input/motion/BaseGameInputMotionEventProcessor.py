# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2009 AllBinary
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
# package org.allbinary.android.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.android.input.motion.MotionEventProcessor import MotionEventProcessor


@java_inherited_overloads
class BaseGameInputMotionEventProcessor(MotionEventProcessor):
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("gameMotionGestureListener", None)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "gameMotionGestureListener" not in vars(self): self.gameMotionGestureListener = None
    

    def __init__(self):
        BaseGameInputMotionEventProcessor._java_defaults(self)
        from ab.org.allbinary.input.motion.gesture.observer.GameMotionGestureListener import GameMotionGestureListener
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureReceiveInterfaceFactory import MotionGestureReceiveInterfaceFactory
        super(BaseGameInputMotionEventProcessor, self).__init__()
        BaseGameInputMotionEventProcessor._init_fields(self)
        self.gameMotionGestureListener = GameMotionGestureListener(MotionGestureReceiveInterfaceFactory.getInstance())
        self.addListener()
    

    def process(self, motionEvent):
        from ab.android.view.MotionEvent import MotionEvent
        pass
    

    def addListener(self):
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        motionGesturesHandler = BasicMotionGesturesHandler.getInstance()
        motionGesturesHandler.addListenerInterface(self.gameMotionGestureListener)
# from android.view.MotionEvent import MotionEvent
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.input.motion.gesture.observer.GameMotionGestureListener import GameMotionGestureListener
# from org.allbinary.input.motion.gesture.observer.MotionGestureReceiveInterfaceFactory import MotionGestureReceiveInterfaceFactory
# from org.allbinary.string.CommonStrings import CommonStrings


