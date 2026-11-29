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
# package org.allbinary.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.motion.MotionRecognizer import MotionRecognizer


@java_inherited_overloads
class OnlyTouchButtonRecognizer(MotionRecognizer):
    def _java_defaults(self):
        vars(self).setdefault("touchButtonRecognizer", None)
        vars(self).setdefault("touchButtonProcessing", False)

    def _init_fields(self):
        if "touchButtonRecognizer" not in vars(self): self.touchButtonRecognizer = None
        self.touchButtonProcessing = False
    

    def __init__(self):
        OnlyTouchButtonRecognizer._java_defaults(self)
        from ab.org.allbinary.input.motion.button.TouchButtonRecognizer import TouchButtonRecognizer
        super(OnlyTouchButtonRecognizer, self).__init__()
        OnlyTouchButtonRecognizer._init_fields(self)
        self.touchButtonRecognizer = TouchButtonRecognizer()
    

    # throws Exception
    def processStartMotionEvent(self, x, y, deviceId, modifiers):
        if self.touchButtonRecognizer.pressTouchButtonInput(x, y, deviceId):
            self.touchButtonProcessing = True
    

    # throws Exception
    def processEndMotionEvent(self, x, y, deviceId, modifiers):
        if self.touchButtonProcessing:
            self.touchButtonProcessing = False
        if self.touchButtonRecognizer.releaseTouchButtonInput(x, y, deviceId):
            return
    

    # throws Exception
    def processDraggedMotionEvent(self, x, y, deviceId, modifiers):
        if self.touchButtonProcessing:
            self.touchButtonRecognizer.pressTouchButtonInput(x, y, deviceId)
# from org.allbinary.input.motion.button.TouchButtonRecognizer import TouchButtonRecognizer


