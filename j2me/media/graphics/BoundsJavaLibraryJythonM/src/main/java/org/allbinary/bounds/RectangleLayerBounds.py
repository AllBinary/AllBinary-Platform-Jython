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
# package org.allbinary.bounds

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.bounds.LayerBounds import LayerBounds


@java_inherited_overloads
class RectangleLayerBounds(LayerBounds):
    

    @java_hints(rectangle="Rectangle")
    def __init__(self, rectangle):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        super(RectangleLayerBounds, self).__init__(rectangle)
    

    @java_hints(boundsVisitorInterface="BoundsVisitorInterface")
    def visit(self, boundsVisitorInterface):
        if boundsVisitorInterface.getX() > self.rectangle.getMaxX():
            boundsVisitorInterface.maxX()
        if boundsVisitorInterface.getY() > self.rectangle.getMaxY():
            boundsVisitorInterface.maxY()
        if boundsVisitorInterface.getX() < self.rectangle.getPoint().getX():
            boundsVisitorInterface.minX()
        if boundsVisitorInterface.getY() < self.rectangle.getPoint().getY():
            boundsVisitorInterface.minY()
# from org.allbinary.graphics.Rectangle import Rectangle


