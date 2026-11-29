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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class VectorRotationGenerator(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        self.logUtil = LogUtil.getInstance()
        self.vectorAnimationUtil = VectorAnimationUtil.getInstance()
        self.angleFactory = AngleFactory.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return VectorRotationGenerator.instance
    

    def __init__(self):
        VectorRotationGenerator._init_fields(self)
    

    def getInstance_j1(self, vectorRotationInfo):
        from ab.org.allbinary.vector.VectorInfo import VectorInfo
        return self.getInstanceFrames(vectorRotationInfo.getWidth(), vectorRotationInfo.getHeight(), vectorRotationInfo.getPoints(), vectorRotationInfo.getTotalFrames())

    def getInstance(self=None, *args):
        if self is None and not args: return VectorRotationGenerator.getInstance_j0()
        implementation = VectorRotationGenerator.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, VectorRotationGenerator)(*args)
        return super(VectorRotationGenerator, self).getInstance(*args)
    

    def getInstanceFrames(self, width, height, points, frames):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        try:
            totalAngle = self.angleFactory.TOTAL_ANGLE
            angleIncrement = int(totalAngle / frames)
            pointsBasicArrayList = BasicArrayListS(int(totalAngle / angleIncrement))
            pointBasicArrayList = BasicArrayListS(len(points))
            pointFactory = PointFactory.getInstance()
            size = len(points)
            for index in range(0, size):
                pointBasicArrayList.add(pointFactory.createXY(points[index][0], points[index][1]))
            index = 0
            while index < totalAngle:
                pointsBasicArrayList.add(self.getListAtAngle(width, height, pointBasicArrayList, self.angleFactory.getAt(index)))
                index += angleIncrement
            newPoints = self.vectorAnimationUtil.toAnimationArrayFromListOfPointListWithPointsPerFrame(pointsBasicArrayList, pointBasicArrayList.size())
            return newPoints
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return NullUtil.getInstance().NULL_INT_ARRAY_ARRAY_ARRAY
    

    # throws Exception
    def getListAtAngle(self, width, height, pointBasicArrayList, angle):
        from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
        from ab.org.allbinary.math.Angle import Angle
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        graphicsPipe = BasicGraphicsPipeline(pointBasicArrayList)
        graphicsPipe.createMatrix()
        graphicsPipe.translate(-int(width) >> (int(1) & 31), -int(height) >> (int(1) & 31))
        graphicsPipe.rotateToAngle(angle)
        graphicsPipe.translate((int(width) >> (int(1) & 31)), (int(height) >> (int(1) & 31)))
        return graphicsPipe.getMatrix()
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListS import BasicArrayListS
# from org.allbinary.vector.VectorInfo import VectorInfo
from ab.org.allbinary.animation.VectorAnimationUtil import VectorAnimationUtil


def _VectorRotationGenerator_instance():
    return VectorRotationGenerator()

lazy_static(VectorRotationGenerator, "instance", _VectorRotationGenerator_instance)

