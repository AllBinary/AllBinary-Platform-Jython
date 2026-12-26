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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class MotionRectangle(object):

    def _init_fields(self):
        if "rectangle" not in vars(self): self.rectangle = None
        if "pixelDeltaVector" not in vars(self): self.pixelDeltaVector = None
    

    @java_hints(rectangle="Rectangle")
    def __init__(self, rectangle):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        MotionRectangle._init_fields(self)
        self.setRectangle(rectangle)
        self.setPixelDeltaVector(BasicArrayListD())
    

    def getRectangle(self):
        return self.rectangle
    

    @java_hints(rectangle="Rectangle")
    def setRectangle(self, rectangle):
        self.rectangle = rectangle
    

    def getPixelDeltaVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.pixelDeltaVector
    

    @java_hints(pixelDeltaVector="BasicArrayList")
    def setPixelDeltaVector(self, pixelDeltaVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.pixelDeltaVector = pixelDeltaVector
    

    def clone(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        motionRectangle = MotionRectangle(self.getRectangle().clone())
        motionRectangle.setPixelDeltaVector(self.getPixelDeltaVector().clone())
        return motionRectangle
# from java.awt.Rectangle import Rectangle
# from java.util.Vector import Vector
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


