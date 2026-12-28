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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints
from ab.java.lang.JavaRuntimeStatic import java_mixed_overload

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class VectorMirrorGenerator(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.vectorAnimationUtil = VectorAnimationUtil.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return VectorMirrorGenerator.instance
    

    def __init__(self):
        VectorMirrorGenerator._init_fields(self)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(points="list[list[list[int]]]", width="int")
    def getInstance_j2_1(self, points, width):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        try:
            pointFactory = PointFactory.getInstance()
            pointBasicArrayList = None
            nextPoints = None
            size2 = 0
            size = len(points)
            pointsBasicArrayList = BasicArrayListS(size)
            for frame in range(0, size):
                nextPoints = points[frame]
                size2 = len(nextPoints)
                pointBasicArrayList = BasicArrayListS(size2)
                for index in range(0, size2):
                    pointBasicArrayList.add(pointFactory.createXY(nextPoints[index][0], nextPoints[index][1]))
                pointsBasicArrayList.add(pointBasicArrayList)
            for index in range(0, len(points)):
                pointsBasicArrayList.add((getattr(self, "getInstance_j2_2", self.getInstance) if type(self).__name__ == "VectorMirrorGenerator" else self.getInstance)(pointsBasicArrayList.objectArray[index], width))
            newPoints = self.vectorAnimationUtil.toAnimationArrayFromListOfPointList(pointsBasicArrayList)
            return newPoints
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return NullUtil.getInstance().NULL_INT_ARRAY_ARRAY_ARRAY
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(pointBasicArrayList="BasicArrayList", width="int")
    def getInstance_j2_2(self, pointBasicArrayList, width):
        from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        graphicsPipe = BasicGraphicsPipeline(pointBasicArrayList)
        graphicsPipe.createMatrix()
        graphicsPipe.mirror(width)
        return graphicsPipe.getMatrix()

    @java_mixed_overload
    def getInstance(self=None, *args):
        if self is None and not args: return VectorMirrorGenerator.getInstance_j0()
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], list)) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool):
            return VectorMirrorGenerator.__dict__["getInstance_j2_1"].__get__(self, VectorMirrorGenerator)(*args)
        if len(args) == 2:
            return VectorMirrorGenerator.__dict__["getInstance_j2_2"].__get__(self, VectorMirrorGenerator)(*args)
        implementation = VectorMirrorGenerator.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, VectorMirrorGenerator)(*args)
        return super(VectorMirrorGenerator, self).getInstance(*args)
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListS import BasicArrayListS
from ab.org.allbinary.animation.VectorAnimationUtil import VectorAnimationUtil


def _VectorMirrorGenerator_instance():
    return VectorMirrorGenerator()

lazy_static(VectorMirrorGenerator, "instance", _VectorMirrorGenerator_instance)

