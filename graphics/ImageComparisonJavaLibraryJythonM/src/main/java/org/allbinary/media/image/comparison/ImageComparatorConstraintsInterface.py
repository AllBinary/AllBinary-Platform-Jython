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
# package org.allbinary.media.image.comparison

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class ImageComparatorConstraintsInterface(object):
    

    def getMaxNonMatchingPixelDeltas(self):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rectangle="Rectangle")
    def isCollisionWithAvoidRectangles_j1_1(self, rectangle):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(point="GPoint")
    def isCollisionWithAvoidRectangles_j1_2(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()

    def isCollisionWithAvoidRectangles(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Rectangle" for base in type(args[0]).__mro__)):
            return ImageComparatorConstraintsInterface.__dict__["isCollisionWithAvoidRectangles_j1_1"].__get__(self, ImageComparatorConstraintsInterface)(*args)
        if len(args) == 1:
            return ImageComparatorConstraintsInterface.__dict__["isCollisionWithAvoidRectangles_j1_2"].__get__(self, ImageComparatorConstraintsInterface)(*args)
        implementation = ImageComparatorConstraintsInterface.__dict__.get("isCollisionWithAvoidRectangles_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageComparatorConstraintsInterface)(*args)
        return super(ImageComparatorConstraintsInterface, self).isCollisionWithAvoidRectangles(*args)
    

    @java_hints(frame="int", point="GPoint", color="Color")
    def isColorAllowed(self, frame, point, color):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(bufferedImage="BufferedImage")
    def isImageValid(self, bufferedImage):
        raise NotImplementedError()
    

    @java_hints(frame="int")
    def isFrameAllowed(self, frame):
        raise NotImplementedError()
# from java.awt.Rectangle import Rectangle
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.graphics.GPoint import GPoint


