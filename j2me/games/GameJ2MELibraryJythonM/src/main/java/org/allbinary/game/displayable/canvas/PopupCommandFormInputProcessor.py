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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.displayable.canvas.CommandFormInputProcessor import CommandFormInputProcessor


@java_inherited_overloads
class PopupCommandFormInputProcessor(CommandFormInputProcessor):
    

    def __init__(self, gameKeyEventList, playerInputId, gameCanvas, form, popupMenuInputProcessor):
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(PopupCommandFormInputProcessor, self).__init__(gameKeyEventList, playerInputId, gameCanvas, form)
    

    # throws Exception
    def processInput(self, key):
        return java_super_call(super(PopupCommandFormInputProcessor, self), "processInput", key)
    

    # throws Exception
    def processMotionInput(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        java_super_call(super(PopupCommandFormInputProcessor, self), "processMotionInput", motionGestureEvent)
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.util.BasicArrayList import BasicArrayList


