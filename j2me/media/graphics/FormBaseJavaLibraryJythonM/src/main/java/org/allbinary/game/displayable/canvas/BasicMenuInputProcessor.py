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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
from ab.org.allbinary.input.motion.gesture.observer.BaseMotionGestureEventListener import BaseMotionGestureEventListener


@java_inherited_overloads
class BasicMenuInputProcessor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PlayerGameInput, BaseMotionGestureEventListener))
    def _java_defaults(self):
        vars(self).setdefault("motionGestureEventList", None)
        vars(self).setdefault("canvas", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.motionGestureEventList = BasicArrayListD()
        self.canvas = NullCanvas.NULL_CANVAS
    

    def __init__(self, gameKeyEventList, playerInputId, gameCanvas):
        BasicMenuInputProcessor._java_defaults(self)
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(BasicMenuInputProcessor, self).__init__(gameKeyEventList, BasicArrayListD(), playerInputId)
        BasicMenuInputProcessor._init_fields(self)
        self.canvas = gameCanvas
    

    def onMotionGestureEvent(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        self.motionGestureEventList.add(motionGestureEvent)
    

    def onScrolledMotionGestureEvent(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        pass
    

    def setCanvas(self, canvas):
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        self.canvas = canvas
    

    def getCanvas(self):
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        return self.canvas
    

    # throws Exception
    def processInputList(self):
        return -1
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


