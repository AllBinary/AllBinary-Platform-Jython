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
# package org.allbinary.input.media.image.capture

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class CapturedImageWorkerResultsEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("frame", None)
        vars(self).setdefault("bufferedImage", None)

    def _init_fields(self):
        if "frame" not in vars(self): self.frame = None
        if "bufferedImage" not in vars(self): self.bufferedImage = None
    

    @java_hints(anyType="object", frame="int", bufferedImage="BufferedImage")
    def __init__(self, anyType, frame, bufferedImage):
        CapturedImageWorkerResultsEvent._java_defaults(self)
        super(CapturedImageWorkerResultsEvent, self).__init__(anyType)
        CapturedImageWorkerResultsEvent._init_fields(self)
        self.frame = frame
        self.setBufferedImage(bufferedImage)
    

    def getBufferedImage(self):
        return self.bufferedImage
    

    @java_hints(bufferedImage="BufferedImage")
    def setBufferedImage(self, bufferedImage):
        self.bufferedImage = bufferedImage
    

    def getFrame(self):
        return self.frame
# from java.awt.image.BufferedImage import BufferedImage


