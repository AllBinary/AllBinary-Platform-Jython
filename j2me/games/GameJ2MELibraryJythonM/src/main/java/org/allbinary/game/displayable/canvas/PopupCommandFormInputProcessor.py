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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.displayable.canvas.CommandFormInputProcessor import CommandFormInputProcessor


@java_inherited_overloads
class PopupCommandFormInputProcessor(CommandFormInputProcessor):
    

    @java_hints(gameKeyEventList="BasicArrayList", playerInputId="int", gameCanvas="MyCanvas", form="ScrollSelectionForm", popupMenuInputProcessor="PopupMenuInputProcessor")
    def __init__(self, gameKeyEventList, playerInputId, gameCanvas, form, popupMenuInputProcessor):
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(PopupCommandFormInputProcessor, self).__init__(gameKeyEventList, playerInputId, gameCanvas, form)
    

    # throws Exception
    @java_hints(key="int")
    def processInput(self, key):
        return java_super_call(super(PopupCommandFormInputProcessor, self), "processInput", key)
    

    # throws Exception
    @java_hints(motionGestureEvent="MotionGestureEvent")
    def processMotionInput(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        java_super_call(super(PopupCommandFormInputProcessor, self), "processMotionInput", motionGestureEvent)
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.util.BasicArrayList import BasicArrayList


