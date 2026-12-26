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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class MotionRectanglesResultsEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("frame", None)
        vars(self).setdefault("motionRectangles", None)

    def _init_fields(self):
        if "frame" not in vars(self): self.frame = None
        if "motionRectangles" not in vars(self): self.motionRectangles = None
    

    @java_hints(anyType="object", frame="int", motionRectangles="MotionRectangles")
    def __init__(self, anyType, frame, motionRectangles):
        MotionRectanglesResultsEvent._java_defaults(self)
        super(MotionRectanglesResultsEvent, self).__init__(anyType)
        MotionRectanglesResultsEvent._init_fields(self)
        self.frame = frame
        self.setMotionRectangles(motionRectangles)
    

    def getMotionRectangles(self):
        return self.motionRectangles
    

    @java_hints(motionRectangles="MotionRectangles")
    def setMotionRectangles(self, motionRectangles):
        self.motionRectangles = motionRectangles
    

    def getFrame(self):
        return self.frame


