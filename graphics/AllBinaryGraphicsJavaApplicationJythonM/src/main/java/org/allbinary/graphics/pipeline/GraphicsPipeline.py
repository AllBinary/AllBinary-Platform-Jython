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
# package org.allbinary.graphics.pipeline

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline


@java_inherited_overloads
class GraphicsPipeline(BasicGraphicsPipeline):
    

    @java_hints(points="BasicArrayList")
    def __init__(self, points):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(GraphicsPipeline, self).__init__(points)
    

    # throws Exception
    @java_hints(aTheta="float")
    def rotateTheta(self, aTheta):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        newVector = BasicArrayListD()
        size = self.pointBasicArrayList.size()
        for index in range(0, size):
            secondPoint = self.pointBasicArrayList.get(index)
            secondX = (secondPoint.getX() * math.cos(aTheta)) - (secondPoint.getY() * math.sin(aTheta))
            secondY = (secondPoint.getX() * math.sin(aTheta)) + (secondPoint.getY() * math.cos(aTheta))
            point = PointFactory.getInstance().createXY((java_d2i(secondX)), (java_d2i(secondY)))
            newVector.add(point)
        self.pointBasicArrayList = newVector
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


